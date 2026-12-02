# Digital audit (free)

**For the AI:** run this audit yourself wherever you can reach the site, and ask the person to look only where you cannot (anything behind a login). Mark every finding VERIFIED (you or they saw it), OPEN (needs a login or more information), or WRONG (it failed the check). Never invent a score or a number. When done, turn the findings into a fix list that points to `diy-website-steps.md`.

**For the person:** about 30 minutes with your AI. You need the church's web address. Some checks need owner access to Google tools; if you do not manage the site, skip those and note who does.

## What to check

### 1. A first-time guest on a phone

Open the home page and one church page on a phone (or ask the person to). Time these tasks: find service times, find the address and tap it into a map, find what to expect and kids information, and find how to plan a visit. Each should take under 30 seconds. Note anything that took longer, overlapped, or was hard to tap.

### 2. Speed and basics (PageSpeed Insights)

Run the home page, one church page, and the messages page, for mobile and desktop.
- Claude Code can call the public API: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<page>&strategy=mobile&category=performance&category=accessibility&category=best-practices&category=seo` (and `strategy=desktop`). If it says the quota is used up, use the web tool instead.
- Anyone can use https://pagespeed.web.dev.

Record the four scores per page and strategy, and the top items under Insights or Diagnostics. Scores vary a little between runs; run twice if a number looks odd. Small sites often show "No data" for real-user results; that is normal.

### 3. Every church page

For each church in the family: does the page have its own title and description, service times, the address with a map link, who leads it, kids and students information, and a clear next step? Is the content specific to that church, or a copy of another church's page with the name swapped?

### 4. The same details everywhere

Compare service times, address, and phone number for each church across the website, its Google Business Profile, the app, and its social pages. List every mismatch.

### 5. Google Business Profiles

Search each church by name on a phone. Is a profile shown? Is the name right, the category right, the hours and service details right, the website link right, photos recent, and recent reviews answered? (Google Business Profile Help covers each of these.)

### 6. Titles and descriptions

Search `site:<the church's domain>` in Google, or read each main page's settings. Flag pages with no title, the same title as another page, or a vague one such as "Home". Per Google Search Central, titles and descriptions help create what shows in results, and Google may rewrite them.

### 7. Messages and articles

Does each message page say what the message is about (title, passage, a short summary)? Is there a blog or articles section, and when was the last post?

### 8. Accessibility, security, and links

Images described with alt text, readable contrast (PageSpeed's Accessibility section flags both), HTTPS with no browser warnings, `http://` moving to `https://`, and no broken links in the main menu and footer.

### 9. Measurement

Read the page source for Google Analytics or Google Tag Manager tags. Ask whether key actions are tracked: plan a visit, give, group sign-up, and contact form. Search Console needs owner access: ask whether it is set up and a sitemap submitted (OPEN until someone checks).

## The report

1. A table: check, page or church, finding, VERIFIED / OPEN / WRONG.
2. A fix list sorted by impact on a first-time guest: blocks guests, hurts results, minor. Each fix names the step in `diy-website-steps.md`, who does it (you, the communications team, the site manager), and a time estimate.
3. Three lines: what is strong, what to fix first, and when to re-run this audit (monthly is good).

## Sources

Google Search Central (SEO Starter Guide, title links, snippets, Core Web Vitals, spam policies), Google Business Profile Help, and PageSpeed Insights documentation. Rules and thresholds change; check the current page before relying on one.
