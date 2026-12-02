#!/usr/bin/env python3
"""Refresh the skills copied from their authors' repos (listed in scripts/upstream.json).

Usage:
  python3 -B scripts/sync-upstream.py                      # refresh every source
  python3 -B scripts/sync-upstream.py --only deslop        # refresh one source
  python3 -B scripts/sync-upstream.py --stage DIR          # write the refreshed copies to DIR only
  python3 -B scripts/sync-upstream.py --make-patch NAME    # save your edits to NAME's copies as its patch
  python3 -B scripts/sync-upstream.py --approve-licenses NAME   # after reading them: accept NAME's current license files
  python3 -B scripts/sync-upstream.py --verify             # rebuild every copy at its recorded commit and compare

For each source it clones the author's repo, checks that every license and notice
file is one a person approved (by hash), refuses symlinks, copies the listed folders,
applies the kit's text rules to prose (never to scripts or data files), applies the
kit's fixes from scripts/patches/<name>.patch, marks every changed file, and only
then, once every source has staged cleanly, replaces the folders in the kit. Any
staging or check failure stops before the kit is touched (a disk or permission error
while replacing can still leave a partial update; run the sync again). credits/upstream-lock.json records the commit
used and a hash of every copied file; privacy-scan.py relaxes its checks only for
files that still match those hashes, and --verify proves the hashes are honest.
"""
import argparse
import fnmatch
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "scripts" / "upstream.json"
PATCHES = ROOT / "scripts" / "patches"
LOCK = ROOT / "credits" / "upstream-lock.json"
CHANGES = "KIT-CHANGES.txt"
DEP_DIR = "third-party-licenses"
NOTE = "Changed by this kit from the author's version. KIT-CHANGES.txt in this skill's folder lists each change."
NOTE_MD = f"<!-- {NOTE} -->"
PROSE = {".md", ".markdown", ".txt"}  # the only files the kit rewrites or patches
LICENSE_NAME = re.compile(r"(?i)(^|/)(licen[cs]e|notice|copying|copyright|patents)([._-][^/]*)?$")


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def run_bytes(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True).stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def is_code(f, code_suffixes):
    """Scripts and data files from other authors are never rewritten (a dash can be part of a
    regex or a string a program needs). privacy-scan.py uses the same test."""
    if f.suffix.lower() in code_suffixes:
        return True
    with open(f, "rb") as fh:
        return fh.read(2) == b"#!"


def safe_rel(rel):
    """A lock path the sync may delete: relative, no '..', inside skills/ or credits/licenses/, and
    with no symlinked folder on the way (a symlink at the end is removed itself, never followed)."""
    pp = pathlib.PurePosixPath(rel)
    if pp.is_absolute() or any(x in ("", ".", "..") for x in rel.split("/")) or \
            pp.parts[0] not in ("skills", "credits") or (pp.parts[0] == "credits" and pp.parts[1:2] != ("licenses",)):
        return False
    d = ROOT
    for part in pp.parts[:-1]:
        d = d / part
        if d.is_symlink():
            return False
    return True


def safe_dest(rel, kind, root):
    """A manifest destination the sync may replace: a skill folder skills/NAME[/...] or a file
    credits/licenses/FILE, with no symlink anywhere on the way under root, the end included."""
    parts = rel.split("/")
    if any(x in ("", ".", "..") for x in parts) or pathlib.PurePosixPath(rel).is_absolute():
        return False
    if kind == "item" and not (parts[0] == "skills" and len(parts) >= 2):
        return False
    if kind == "license" and not (parts[:2] == ["credits", "licenses"] and len(parts) == 3):
        return False
    d = root
    for part in parts:
        d = d / part
        if d.is_symlink():
            return False
    return True


def check_dests(manifest, root):
    """Every destination valid, and no two overlapping (one source could wipe another's folder)."""
    dests = [(d, k, s["name"]) for s in manifest["sources"]
             for k, m in (("item", s["items"]), ("license", s["license"])) for d in m.values()]
    bad = [d for d, k, _ in dests if not safe_dest(d, k, root)]
    for i, (a, _, na) in enumerate(dests):
        for b, _, nb in dests[i + 1:]:
            if under(a, b) or under(b, a):
                bad.append(f"{a} ({na}) overlaps {b} ({nb})")
    if bad:
        raise SystemExit(f"unsafe or overlapping destinations in scripts/upstream.json (nothing was changed): {', '.join(bad[:5])}")


def under(path, prefix):
    return prefix == "." or path == prefix or path.startswith(prefix.rstrip("/") + "/")


def excluded(rel, excludes):
    return any(fnmatch.fnmatch(rel, pat) or rel.startswith(pat.rstrip("/") + "/") for pat in excludes)


def check_tree(source, clone):
    """Refuse symlinks in anything copied, and refuse license or notice files nobody approved."""
    excludes = source.get("exclude", [])
    copied = [*source["items"], *source["license"]]
    found = {}
    for line in run(["git", "ls-tree", "-r", "HEAD"], cwd=clone).splitlines():
        meta, path = line.split("\t", 1)
        mode = meta.split()[0]
        in_copy = any(under(path, p) for p in copied) and not excluded(path, excludes)
        if in_copy and mode == "120000":
            raise SystemExit(f"{source['name']}: {path} is a symlink; the kit never copies links. Exclude it in scripts/upstream.json.")
        # License and notice files inside what we copy, or in any folder above it (they govern it too).
        parent = path.rsplit("/", 1)[0] if "/" in path else "."
        governs = in_copy or any(under(p, parent) for p in source["items"])
        if LICENSE_NAME.search(path) and governs:
            found[path] = sha(run_bytes(["git", "cat-file", "blob", f"HEAD:{path}"], cwd=clone))
    # Every one of them must travel with the copies: copied itself, or identical to a file that is.
    copied_hashes = {h for p, h in found.items()
                     if p in source["license"] or (any(under(p, i) for i in source["items"]) and not excluded(p, excludes))}
    for path, h in found.items():
        if h not in copied_hashes:
            raise SystemExit(
                f"{source['name']}: {path} governs the copied files but is not copied. Read it, then add it to "
                f"this source's \"license\" map in scripts/upstream.json (credits/licenses/{source['name']}-...).")
    return found


def apply_text_rules(folder, source, code_suffixes, changed, keep=()):
    """Prose only: replace long dashes and strip the skill prefix. `changed` maps file to rules applied."""
    for f in sorted(folder.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in PROSE or is_code(f, code_suffixes) or LICENSE_NAME.search(f.name) or f in keep:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new, rules = text, []
        if "\u2014" in new:
            if source.get("emdash") == "marker":
                # deslop quotes bad writing on purpose; keep the example visible without the character
                new = re.sub(r"[ \t]*\u2014[ \t]*", " [em dash] ", new)
                rules.append("long dashes in examples shown as [em dash]")
            else:
                # a dash before punctuation just goes; one starting a line moves its comma up a line
                new = re.sub(r"[ \t]*\u2014[ \t]*(?=[,.;:!?)])", "", new)
                new = re.sub(r"[ \t]*\n[ \t]*\u2014[ \t]*", ",\n", new)
                new = re.sub(r"[ \t]*\u2014[ \t]*", ", ", new)
                new = re.sub(r", (?=\n)", ",", new)
                rules.append("long dashes replaced with commas")
        prefix = source.get("strip_prefix")
        if prefix and prefix in new:
            new = new.replace(prefix, "")
            rules.append(f"'{prefix}' skill prefix removed")
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed.setdefault(f, []).extend(rules)


def add_note(f):
    """Put a short change notice inside a changed file (Apache 2.0 section 4(b))."""
    text = f.read_text(encoding="utf-8")
    if NOTE in text:
        return
    if f.suffix.lower() == ".md":
        m = re.match(r"---\n.*?\n---\n", text, re.S)
        cut = m.end() if m else 0
        text = text[:cut] + NOTE_MD + "\n" + ("\n" if m else "\n") + text[cut:]
    else:
        text = NOTE + "\n\n" + text
    f.write_text(text, encoding="utf-8")


def strip_note(text):
    return text.replace(NOTE_MD + "\n\n", "", 1).replace(NOTE + "\n\n", "", 1)


def write_change_notes(stage, source, commit, changed):
    for d in source["items"].values():
        folder = stage / d
        rows = []
        for f in sorted(changed):
            if folder in f.parents:
                rows.append(f"  {f.relative_to(folder).as_posix()}: {'; '.join(changed[f])}")
                add_note(f)
        if rows:
            (folder / CHANGES).write_text(
                f"Copied from https://github.com/{source['repo']} at commit {commit}.\n"
                "This kit changed these files from the author's version (each also says so at its top):\n"
                + "\n".join(rows) + "\n"
                "Everything else in this folder is the author's file, unchanged. See credits/CREDITS.md.\n",
                encoding="utf-8")


def stage_source(source, workdir, code_suffixes, approved_check=True, finish=True, commit=None):
    """Clone, check, copy, and apply rules (and, if finish, patches and notices) into workdir/stage.
    Returns (stage_dir, commit, license_hashes)."""
    clone = (workdir / "clone").resolve()
    clone.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://github.com/{source['repo']}"
    if "." in source["items"]:
        run(["git", "clone", "--quiet", "--depth", "1", url, str(clone)])
    else:
        # Download only the folders and license files we copy, not the whole repo.
        run(["git", "clone", "--quiet", "--depth", "1", "--filter=blob:none", "--no-checkout", url, str(clone)])
        run(["git", "sparse-checkout", "set", "--no-cone", *[f"/{p}" for p in [*source["items"], *source["license"]]]], cwd=clone)
        run(["git", "checkout", "--quiet"], cwd=clone)
    if commit:
        # A recorded commit (for --verify and --make-patch), not the author's latest.
        run(["git", "fetch", "--quiet", "--depth", "1", "--filter=blob:none", "origin", commit], cwd=clone)
        run(["git", "checkout", "--quiet", "--detach", commit], cwd=clone)
    commit = run(["git", "rev-parse", "HEAD"], cwd=clone)
    licenses = check_tree(source, clone)
    approved = source.get("approved_licenses", {})
    if approved_check and licenses != approved:
        diff = sorted(set(licenses) ^ set(approved) | {p for p in licenses if approved.get(p) not in (None, licenses[p])})
        raise SystemExit(
            f"{source['name']}: license or notice files changed upstream ({', '.join(diff)}). Nothing was changed. "
            f"Read them at https://github.com/{source['repo']}, update credits/CREDITS.md if the terms changed, then run "
            f"python3 -B scripts/sync-upstream.py --approve-licenses {source['name']}")
    stage = clone.parent / "stage"
    excludes = source.get("exclude", [])

    def ignore(dirpath, names):
        rel_dir = pathlib.Path(dirpath).relative_to(clone).as_posix()
        return {n for n in names if n in (".git", "__pycache__", ".DS_Store")
                or excluded(n if rel_dir == "." else f"{rel_dir}/{n}", excludes)}

    for src, dest in source["items"].items():
        src_path = clone / src
        if src_path.is_symlink() or not src_path.is_dir():
            raise SystemExit(f"{source['name']}: {src} is missing upstream; update scripts/upstream.json")
        shutil.copytree(src_path, stage / dest, ignore=ignore, symlinks=True)
    license_copies = set()  # license texts placed in skill folders: never rewritten, whatever their name
    for src, dest in source["license"].items():
        if (clone / src).is_symlink() or not (clone / src).is_file():
            raise SystemExit(f"{source['name']}: license file {src} is missing upstream; stop and check the license")
        (stage / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(clone / src, stage / dest)
        # Each copied folder also carries the license, so it stays with the skill if copied alone.
        # Skip it only if the folder already holds the same text; never overwrite a different file.
        h = sha((clone / src).read_bytes())
        for d in source["items"].values():
            if h not in {sha(f.read_bytes()) for f in (stage / d).rglob("*") if f.is_file()}:
                name = pathlib.Path(src).name
                if (stage / d / name).exists():
                    name = pathlib.PurePosixPath(dest).name
                if (stage / d / name).exists():
                    raise SystemExit(f"{source['name']}: no free name for {src} in {d}")
                shutil.copy2(clone / src, stage / d / name)
                license_copies.add(stage / d / name)
    links = [p for p in stage.rglob("*") if p.is_symlink()]
    if links:
        raise SystemExit(f"{source['name']}: symlinks found after copy ({links[0]}); nothing was changed")
    changed = {}
    for d in source["items"].values():
        apply_text_rules(stage / d, source, code_suffixes, changed, license_copies)
    if not finish:
        return stage, commit, licenses
    patch = PATCHES / f"{source['name']}.patch"
    if patch.is_file():
        for l in patch.read_text(encoding="utf-8").splitlines():
            if l.startswith(("+++ ", "--- ")) and l[4:].strip() != "/dev/null" and \
                    (pathlib.PurePosixPath(l[4:].strip()).suffix.lower() not in PROSE or LICENSE_NAME.search(l[4:].strip())):
                raise SystemExit(f"{source['name']}: {patch.relative_to(ROOT)} changes {l[4:].strip()}; kit patches may "
                                 "only change .md or .txt files that are not license or notice files. Nothing was changed.")
        try:
            run(["git", "apply", "--whitespace=nowarn", str(patch)], cwd=stage)
        except subprocess.CalledProcessError as e:
            raise SystemExit(
                f"{source['name']}: the kit's fixes in {patch.relative_to(ROOT)} no longer apply to upstream "
                f"commit {commit[:12]}. Nothing was changed for this source. Details: {e.stderr.strip()}")
        for l in patch.read_text(encoding="utf-8").splitlines():
            if l.startswith("+++ b/"):
                changed.setdefault(stage / l[len("+++ b/"):].strip(), []).append(
                    f"kit fixes (scripts/patches/{source['name']}.patch)")
    write_change_notes(stage, source, commit, changed)
    # Last check, after every rule and patch: each license and notice file that governs a copied folder
    # is still inside that folder, byte for byte, and each mapped license reached credits/licenses.
    for src, dest in source["items"].items():
        have = {sha(f.read_bytes()) for f in (stage / dest).rglob("*") if f.is_file()}
        for path, h in licenses.items():
            parent = path.rsplit("/", 1)[0] if "/" in path else "."
            if (under(path, src) or under(src, parent)) and not excluded(path, excludes) and h not in have:
                raise SystemExit(f"{source['name']}: {path} would be missing or changed in {dest}; nothing was changed")
    for src, dest in source["license"].items():
        if sha((stage / dest).read_bytes()) != licenses.get(src):
            raise SystemExit(f"{source['name']}: {dest} does not match the approved {src}; nothing was changed")
    # License texts for libraries an author bundled without one (kept in credits/licenses/).
    for kit_path in source.get("extra_notices", []):
        for d in source["items"].values():
            (stage / d / DEP_DIR).mkdir(exist_ok=True)
            shutil.copy2(ROOT / kit_path, stage / d / DEP_DIR / pathlib.Path(kit_path).name)
    return stage, commit, licenses


def make_patch(source, code_suffixes, commit):
    """Diff the kit's copies (your edits) against the author's version, at the commit the copies came
    from, with only the text rules applied."""
    with tempfile.TemporaryDirectory() as tmp:
        stage, commit, _ = stage_source(source, pathlib.Path(tmp), code_suffixes, finish=False, commit=commit)
        pair = pathlib.Path(tmp) / "pair"
        files = set()
        for d in source["items"].values():
            for base in (stage, ROOT):
                for f in (base / d).rglob("*"):
                    rel = f.relative_to(base).as_posix()
                    if f.is_file() and f.name != CHANGES and f"/{DEP_DIR}/" not in f"/{rel}":
                        files.add(rel)
        out = []
        for rel in sorted(files):
            old, new = stage / rel, ROOT / rel
            a = old.read_bytes() if old.is_file() else None
            b = new.read_bytes() if new.is_file() else None
            if b is not None:
                try:
                    b = strip_note(b.decode("utf-8")).encode("utf-8")
                except UnicodeDecodeError:
                    pass
            if a == b:
                continue
            if pathlib.PurePosixPath(rel).suffix.lower() not in PROSE:
                raise SystemExit(f"{rel}: kit patches may only change .md or .txt files; undo that edit or drop the source")
            for side, data in (("a", a), ("b", b)):
                if data is not None:
                    (pair / side / rel).parent.mkdir(parents=True, exist_ok=True)
                    (pair / side / rel).write_bytes(data)
            args = [str(pair / "a" / rel) if a is not None else "/dev/null",
                    str(pair / "b" / rel) if b is not None else "/dev/null"]
            r = subprocess.run(["git", "diff", "--no-index", "--no-color", "--binary", *args],
                               capture_output=True, text=True)
            out.append(r.stdout.replace(f"a{pair}/a/", "a/").replace(f"b{pair}/b/", "b/")
                       .replace(f"{pair}/a/", "").replace(f"{pair}/b/", ""))
        target = PATCHES / f"{source['name']}.patch"
        if out:
            PATCHES.mkdir(exist_ok=True)
            target.write_text("".join(out), encoding="utf-8")
            print(f"wrote {target.relative_to(ROOT)} ({len(out)} files) against {source['repo']} @ {commit[:12]}")
        elif target.exists():
            target.unlink()
            print(f"no edits left; removed {target.relative_to(ROOT)}")
        else:
            print("no edits found")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="sync one source by name")
    ap.add_argument("--stage", help="write refreshed copies to this folder instead of the kit")
    ap.add_argument("--make-patch", metavar="NAME", help="save your edits to NAME's copies as scripts/patches/NAME.patch")
    ap.add_argument("--approve-licenses", metavar="NAME", help="record NAME's current license and notice files as approved")
    ap.add_argument("--verify", action="store_true", help="rebuild each copy at its recorded commit and compare with the lock")
    args = ap.parse_args()

    manifest = load_manifest()
    code_suffixes = {s.lower() for s in manifest["code_suffixes"]}
    by_name = {s["name"]: s for s in manifest["sources"]}

    lock = json.loads(LOCK.read_text(encoding="utf-8")) if LOCK.is_file() else {}
    bad = sorted(rel for entry in lock.values() for rel in entry.get("files", {}) if not safe_rel(rel))
    if bad:
        raise SystemExit(f"unsafe paths in the lock (nothing was changed): {', '.join(bad[:5])}")
    check_dests(manifest, ROOT)

    if args.make_patch or args.approve_licenses:
        name = args.make_patch or args.approve_licenses
        if name not in by_name:
            raise SystemExit(f"no source named {name!r}")
        if args.make_patch:
            make_patch(by_name[name], code_suffixes, lock.get(name, {}).get("commit"))
            return 0
        with tempfile.TemporaryDirectory() as tmp:
            _, commit, licenses = stage_source(by_name[name], pathlib.Path(tmp), code_suffixes,
                                               approved_check=False, finish=False)
        by_name[name]["approved_licenses"] = dict(sorted(licenses.items()))
        MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"approved for {name} at {commit[:12]}:", *licenses, sep="\n  ")
        return 0

    sources = [s for s in manifest["sources"] if not args.only or s["name"] == args.only]
    if not sources:
        raise SystemExit(f"no source named {args.only!r}")

    def staged_files(stage, source):
        files = {}
        for dest in [*source["items"].values(), *source["license"].values()]:
            out = stage / dest
            for f in ([out] if out.is_file() else sorted(out.rglob("*"))):
                if f.is_file():
                    files[f.relative_to(stage).as_posix()] = sha(f.read_bytes())
        return files

    if args.verify:
        # Rebuild every copy at its recorded commit; the lock must match exactly, file for file.
        problems = [n for n in lock if n not in by_name]
        with tempfile.TemporaryDirectory() as tmp:
            for i, source in enumerate(sources):
                entry = lock.get(source["name"])
                if not entry or entry.get("repo") != source["repo"]:
                    problems.append(f"{source['name']}: not in the lock, or the repo differs")
                    continue
                stage, _, _ = stage_source(source, pathlib.Path(tmp) / str(i), code_suffixes, commit=entry["commit"])
                want = staged_files(stage, source)
                if want != entry["files"]:
                    diff = sorted(set(want) ^ set(entry["files"]) | {k for k in want if entry["files"].get(k) not in (None, want[k])})
                    problems.append(f"{source['name']}: lock differs from a fresh build at {entry['commit'][:12]}: {', '.join(diff[:5])}")
                # And the kit's own files in those folders: same set, same bytes (an extra file counts;
                # files git ignores, like your private voice samples, never get committed and do not).
                dests = [*source["items"].values(), *source["license"].values()]
                listed = run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *dests], cwd=ROOT)
                kit = {f: sha((ROOT / f).read_bytes()) for f in listed.split("\0") if f and (ROOT / f).is_file()}
                if kit != entry["files"]:
                    problems.append(f"{source['name']}: files in the kit differ from the lock (run the sync)")
                print(f"{source['name']}: checked @ {entry['commit'][:12]}")
        if problems:
            raise SystemExit("verify failed:\n  " + "\n  ".join(problems))
        print(f"verify: {len(sources)} source(s) match their recorded commits")
        return 0

    target_root = pathlib.Path(args.stage).resolve() if args.stage else ROOT
    check_dests(manifest, target_root)
    with tempfile.TemporaryDirectory() as tmp:
        # Stage every source first, so a failure in one leaves the kit exactly as it was.
        staged = [(source, *stage_source(source, pathlib.Path(tmp) / str(i), code_suffixes)[:2])
                  for i, source in enumerate(sources)]
        for source, stage, commit in staged:
            dests = [*source["items"].values(), *source["license"].values()]
            for dest in dests:
                out = target_root / dest
                if out.is_dir():
                    shutil.rmtree(out)
                out.parent.mkdir(parents=True, exist_ok=True)
                if (stage / dest).is_dir():
                    shutil.copytree(stage / dest, out, symlinks=True)
                else:
                    shutil.copy2(stage / dest, out)
            files = staged_files(stage, source)
            new = lock.get(source["name"], {}).get("commit") != commit
            if not args.stage:
                old = set(lock.get(source["name"], {}).get("files", {}))
                prune(old - set(files))
                lock[source["name"]] = {"repo": source["repo"], "commit": commit, "files": dict(sorted(files.items()))}
            print(f"{source['name']}: {source['repo']} @ {commit[:12]}{' (new)' if new else ''}")

    if not args.stage:
        if not args.only:
            # Sources removed from the manifest: delete the files they left behind.
            for name in [n for n in lock if n not in by_name]:
                prune(set(lock.pop(name).get("files", {})))
        LOCK.write_text(json.dumps(dict(sorted(lock.items())), indent=1) + "\n", encoding="utf-8")
    return 0


def prune(paths):
    """Remove files the sync installed before but no longer manages (only under skills/ or credits/licenses/)."""
    for rel in sorted(paths):
        if not safe_rel(rel):
            raise SystemExit(f"refusing to delete {rel!r}: not a managed path")
        f = ROOT / rel
        if f.is_file() or f.is_symlink():
            f.unlink()
            print(f"  removed {rel} (no longer copied)")
        d = f.parent
        while d != ROOT and d.is_dir() and not any(d.iterdir()):
            d.rmdir()
            d = d.parent


if __name__ == "__main__":
    sys.exit(main())
