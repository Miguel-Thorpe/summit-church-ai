#!/usr/bin/env python3
"""Privacy and secret scan. Run before every commit; it must end with "0 hits".

Usage: python3 scripts/privacy-scan.py [--names FILE]  (default ~/.ai-kits-private/summit-church-ai/private-names.txt)
       python3 scripts/privacy-scan.py --ci   (the weekly sync Action only: no names file there)

--names FILE: one private name per line (people, businesses, brands, places).
Keep that file OUTSIDE this repo, so the names never get committed.
Allowed exceptions in the kit's own files live in scripts/privacy-scan.allow as exact
lines: <path><TAB><full line content>.

Files copied from other authors are relaxed (their public emails, example prices, paths,
and ids are not a leak) only while their bytes match the hash the sync recorded in
credits/upstream-lock.json. Any edit, including the kit's own patches, makes a file
strict again until the sync re-records it; the patches themselves are always scanned.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOW_FILE = ROOT / "scripts" / "privacy-scan.allow"
ALLOW_REL = "scripts/privacy-scan.allow"
BUNDLES = ("summit-church-ai-bundle.md", "summit-church-ai-library.md")
HEADER = re.compile(r"\n===== FILE: ([^\n]+) =====\n\n")

PATTERNS = {
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "API key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{10,}"),
    "AWS key": re.compile(r"AKIA[0-9A-Z]{12,}"),
    "secret assignment": re.compile(r"(?i)(api[_-]?key|secret|password|bearer)[ :=]+[A-Za-z0-9_-]{12,}"),
    "phone number": re.compile(r"\(?\b[0-9]{3}\)?[-. ][0-9]{3}[-. ][0-9]{4}\b"),
    "local path": re.compile(r"/Users/[a-z]"),
    "device or account id": re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"),
    "em dash": re.compile("\u2014"),
}
SECRETS = ("API key", "GitHub token", "AWS key", "secret assignment")
# The same key patterns on raw bytes, for images and fonts (no \b: in bytes it misreads high bytes).
EDGE = rb"(?<![A-Za-z0-9_-])"
SECRET_BYTES = {
    "API key": re.compile(EDGE + rb"sk-[A-Za-z0-9_-]{16,}"),
    "GitHub token": re.compile(EDGE + rb"gh[pousr]_[A-Za-z0-9]{10,}"),
    "AWS key": re.compile(rb"AKIA[0-9A-Z]{12,}"),
    "secret assignment": re.compile(rb"(?i)(api[_-]?key|secret|password|bearer)[ :=]+[A-Za-z0-9_-]{12,}"),
}
PRICE = re.compile(r"\$[0-9]")  # markdown and patches only; shell scripts use $1, $2
LEGAL = re.compile(r"(?i)(^|/)[^/]*(licen[cs]e|notice|copying|copyright|patents)[^/]*$")
THIRD_PARTY_SKIP = {"email address", "phone number", "local path", "device or account id", "price"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--names", default="~/.ai-kits-private/summit-church-ai/private-names.txt",
                    help="file of private names, kept outside the repo (default: %(default)s)")
    ap.add_argument("--ci", action="store_true",
                    help="skip the private-names check (for the sync Action, which may only change copied folders)")
    args = ap.parse_args()

    p = pathlib.Path(args.names).expanduser().resolve()
    name_res = []
    if args.ci:
        print("NOTE: --ci skips private names; run without --ci before any manual commit.")
    else:
        if not p.is_file():
            print(f"ERROR: names file not found: {p}. The scan cannot pass without it.", file=sys.stderr)
            return 2
        names = [n.strip() for n in p.read_text(encoding="utf-8").splitlines() if n.strip()]
        if not names:
            print(f"ERROR: names file is empty: {p}", file=sys.stderr)
            return 2
        name_res = [(n, re.compile(r"(?i)(?<![A-Za-z0-9])" + re.escape(n) + r"(?![A-Za-z0-9])")) for n in names]

    def git(*a):
        return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True).stdout

    # What gets scanned: the staged (index) copy of every tracked file, which is what
    # a commit will contain, plus the working copy of every file git would commit.
    copies = {}  # (rel, where) -> bytes
    for rel in (r for r in git("ls-files", "-z", "--cached").decode("utf-8").split("\0") if r):
        copies[(rel, "staged")] = git("show", f":{rel}")
    for rel in (r for r in git("ls-files", "-z", "--cached", "--others", "--exclude-standard").decode("utf-8").split("\0") if r):
        f = ROOT / rel
        if f.is_symlink():
            print(f"ERROR: {rel} is a symlink; the kit holds no links", file=sys.stderr)
            return 2
        if f.is_file():
            copies[(rel, "working")] = f.read_bytes()

    # The lock says which files came from other authors. Each copy (staged, working) is judged by
    # its own lock and manifest, and a lock entry counts only if it lies inside a folder the manifest
    # says that source fills. `sync-upstream.py --verify` proves the hashes themselves are honest.
    trusted = {}
    for where in ("staged", "working"):
        try:
            manifest = json.loads(copies[("scripts/upstream.json", where)])
            lock = json.loads(copies.get(("credits/upstream-lock.json", where), b"{}"))
        except (KeyError, ValueError) as e:
            print(f"ERROR: cannot read the {where} manifest or lock: {e}", file=sys.stderr)
            return 2
        sources = {s["name"]: s for s in manifest["sources"]}
        trusted[where] = {}
        for name, entry in lock.items():
            src = sources.get(name)
            if not src or entry.get("repo") != src["repo"]:
                print(f"ERROR: {where} lock entry {name!r} matches no source in scripts/upstream.json", file=sys.stderr)
                return 2
            for path, h in entry.get("files", {}).items():
                ok = (all(x not in ("", ".", "..") for x in path.split("/"))
                      and (any(path.startswith(d.rstrip("/") + "/") for d in src["items"].values())
                           or path in src["license"].values()))
                if not ok or path in trusted[where]:
                    print(f"ERROR: {where} lock lists {path!r} under {name}, outside the folders that source fills "
                          "(or twice); run the sync rather than editing the lock", file=sys.stderr)
                    return 2
                trusted[where][path] = h
    code_suffixes = {s.lower() for s in json.loads(copies[("scripts/upstream.json", "working")])["code_suffixes"]}

    def verified(rel, data, where):
        return trusted[where].get(rel) == sha(data)

    # A private name can turn up by coincidence in another author's file (a common word,
    # a photo credit). Those exceptions live beside the names file, outside the repo, as
    # path<TAB>name<TAB>sha256-of-the-exact-line (for an image or font: of the whole file). Each
    # covers that one line, only in an unedited copied file; one that matches nothing fails the scan.
    name_allow = set()
    if not args.ci:
        na = p.with_name("private-names-allow.txt")
        known_names = {n for n, _ in name_res}
        for j, l in enumerate(na.read_text(encoding="utf-8").splitlines() if na.is_file() else [], 1):
            if not l.strip():
                continue
            parts = l.split("\t")
            ok = len(parts) == 3 and parts[1] in known_names
            if ok:
                path, n, h = parts
                data = copies.get((path, "working"))
                ok = data is not None and verified(path, data, "working")
                if ok:
                    try:
                        lines = data.decode("utf-8").splitlines()
                        ok = any(sha(t.encode("utf-8")) == h and n.lower() in t.lower() for t in lines)
                    except UnicodeDecodeError:
                        ok = sha(data) == h  # an image or font: the hash is of the whole file
            if not ok:
                print(f"ERROR: {na}:{j}: stale or invalid name exception (path, name, line hash; unedited copied files only)",
                      file=sys.stderr)
                return 2
            name_allow.add(tuple(parts))
    allow = set()
    if ALLOW_FILE.exists():
        allow = {l for l in ALLOW_FILE.read_text(encoding="utf-8").splitlines() if l.strip()}

    hits = 0
    reported = {}

    def report(rel, i, kind, line, where):
        nonlocal hits
        key = (rel, i, kind, line)
        if key in reported:  # same finding in the staged and working copy: say it once
            return
        reported[key] = where
        hits += 1
        print(f"{rel}:{i}: [{kind}]{' (staged copy)' if where == 'staged' else ''} {line.strip()[:160]}")

    def scan_lines(rel, text, where, relaxed, code, start=1, legal=False):
        for i, line in enumerate(text.splitlines(), start):
            if f"{rel}\t{line}" in allow and not relaxed:
                continue
            found = [k for k, rx in PATTERNS.items() if rx.search(line)]
            if pathlib.PurePosixPath(rel).suffix in (".md", ".patch") and PRICE.search(line):
                found.append("price")
            if relaxed:
                # An author's own script or license text keeps its long dashes; the kit never rewrites those.
                found = [k for k in found if k not in THIRD_PARTY_SKIP and not (k == "em dash" and (code or legal))]
            line_hash = sha(line.encode("utf-8"))
            found += [f"name: {n}" for n, rx in name_res if rx.search(line)
                      and not (relaxed and (rel, n, line_hash) in name_allow)]
            for k in found:
                report(rel, i, k, line, where)

    def canonical_bundles(where):
        """Build the bundles from exactly the files this scan sees, with that copy's build script."""
        with tempfile.TemporaryDirectory() as tmp:
            for (r, w), d in copies.items():
                if w == where and r not in BUNDLES:
                    (pathlib.Path(tmp) / r).parent.mkdir(parents=True, exist_ok=True)
                    (pathlib.Path(tmp) / r).write_bytes(d)
            subprocess.run(["bash", str(pathlib.Path(tmp) / "scripts" / "build-bundle.sh")],
                           capture_output=True, check=True)
            return {b: (pathlib.Path(tmp) / b).read_bytes() for b in BUNDLES}

    built = {w: canonical_bundles(w) for w in ("staged", "working")}
    for w in ("staged", "working"):
        for b in BUNDLES:
            if (b, w) not in copies:
                report(b, 0, "bundle missing; run bash scripts/build-bundle.sh", b, w)

    for (rel, where), data in sorted(copies.items()):
        relaxed = verified(rel, data, where)
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            if relaxed:
                # An image or font byte-identical to the author's: look for keys, tokens, and private
                # names written as plain text inside the bytes. Text hidden by compression is not seen.
                for k, rx in SECRET_BYTES.items():
                    if rx.search(data):
                        report(rel, 0, k, "(binary file)", where)
                for n, _ in name_res:
                    if (rel, n, sha(data)) not in name_allow and \
                            re.search(rb"(?i)(?<![A-Za-z0-9])" + re.escape(n.encode("utf-8")) + rb"(?![A-Za-z0-9])", data):
                        report(rel, 0, f"name: {n}", "(binary file)", where)
                continue
            print(f"ERROR: {rel} ({where} copy) is not text and is not an unedited copied file; check it by hand",
                  file=sys.stderr)
            return 2

        if rel in BUNDLES:
            # A bundle must equal a fresh build from the scanned files. Then its sections were already
            # scanned as files; only the preamble and the header paths are scanned here.
            if data != built[where][rel]:
                report(rel, 1, "bundle out of date, or not exactly what scripts/build-bundle.sh makes; rebuild it",
                       rel, where)
                continue
            first = HEADER.search(text)
            pre_end = first.start() if first else len(text)
            scan_lines(rel, text[:pre_end], where, False, False)
            pos = pre_end
            while pos < len(text):
                m = HEADER.match(text, pos)
                src = m and copies.get((m.group(1), where))
                if not m or src is None or m.group(1) in BUNDLES:
                    report(rel, text.count("\n", 0, pos) + 2, "bundle out of date or not built from kit files; rebuild it",
                           text[pos:pos + 80], where)
                    break
                scan_lines(rel, m.group(1), where, False, False, text.count("\n", 0, pos) + 2)
                body = src.decode("utf-8", "replace")
                if text[m.end():m.end() + len(body)] != body:
                    report(rel, text.count("\n", 0, m.end()) + 1, "bundle section differs from its file; rebuild it",
                           m.group(1), where)
                    break
                pos = m.end() + len(body)
            continue

        if rel == ALLOW_REL:
            # Every allowlist line must be path<TAB>line pointing at a line that exists in that
            # file's matching copy. Stale or malformed entries always fail.
            for i, line in enumerate(text.splitlines(), 1):
                if not line.strip():
                    continue
                path, sep, content = line.partition("\t")
                target = copies.get((path, where))
                if sep and path != ALLOW_REL and target is not None and \
                        content in target.decode("utf-8", "replace").splitlines():
                    continue
                report(rel, i, f"stale or malformed allowlist entry ({where} copy)", line, where)
            continue

        code = pathlib.PurePosixPath(rel).suffix.lower() in code_suffixes or data[:2] == b"#!"
        legal = bool(LEGAL.search(rel)) or rel.startswith("credits/licenses/")
        scan_lines(rel, text, where, relaxed, code, legal=legal)

    print(f"{hits} hits")
    return 0 if hits == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
