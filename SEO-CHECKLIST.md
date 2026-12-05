# FinTrack SEO checklist

Everything technical and on-page is already built into the site. This file covers what only **you** can do after deploying. No one can guarantee a #1 ranking, but these steps give FinTrack the best realistic chance.

## 1. Deploy and sanity-check (day 0)

- [ ] Deploy to Cloudflare Pages and open https://getfintrack.pages.dev/
- [ ] Open `/features`, `/faq`, `/open-source`: they must load. `/features.html` should redirect to `/features`
- [ ] Open a made-up URL: the custom 404 page should appear
- [ ] Open `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/site.webmanifest`, `/.well-known/security.txt`

## 2. Search engines

**Google Search Console** (https://search.google.com/search-console)
- [ ] Add a **URL-prefix** property: `https://getfintrack.pages.dev/`
- [ ] Verify with the HTML tag: run `python3 tools/set_verification.py --google CODE`, redeploy, click Verify
- [ ] Sitemaps, then submit `sitemap.xml`
- [ ] URL Inspection, then **Request indexing** for `/`, `/features`, `/faq`, `/how-it-works`, `/open-source`
- [ ] Check Pages, Enhancements (breadcrumbs, FAQ, software app) and Core Web Vitals after a few days

**Bing Webmaster Tools** (https://www.bing.com/webmasters)
- [ ] Import the site from Search Console (fastest) or verify with `--bing`
- [ ] Submit `sitemap.xml`; Bing also powers DuckDuckGo, Yahoo and ChatGPT search results

**Others (optional)**
- [ ] Yandex Webmaster (`--yandex`), Naver Search Advisor (`--naver`), Baidu (`--baidu`; Baidu rarely indexes `pages.dev` sites well)
- [ ] Pinterest (`--pinterest`) and Meta domain verification (`--facebook`) if you plan social sharing

## 3. Test tools (run on the live URL)

- [ ] Rich Results Test: https://search.google.com/test/rich-results
- [ ] Schema Markup Validator: https://validator.schema.org/
- [ ] PageSpeed Insights: https://pagespeed.web.dev/ (aim for 90+ on all four scores)
- [ ] Security headers: https://securityheaders.com/
- [ ] Facebook Sharing Debugger, LinkedIn Post Inspector and the X card preview for the social image
- [ ] Mobile usability in Chrome DevTools, plus the WAVE accessibility checker

## 4. When the Play Store listing goes live

- [ ] Replace the "coming soon" button with the official Google Play badge (see `CONFIG.md`, section 3)
- [ ] Add the Play URL to the schema `installUrl` and `sameAs`
- [ ] Update the "coming soon" FAQ answers, bump `LASTMOD`, rebuild, redeploy
- [ ] Re-request indexing for `/` and `/faq`

## 5. Off-page SEO (what moves rankings most)

Backlinks and brand mentions matter more than anything else you can change on the site.

- [ ] **GitHub repositories** (both the app and the website):
  - Add the website URL `https://getfintrack.pages.dev/` in the About box
  - Description suggestion: `Free, privacy-first personal finance app for Android. Expense tracker, budget planner and bill reminder that saves everything in your own Google Sheet.`
  - Topics: `personal-finance`, `expense-tracker`, `budget-planner`, `finance-app`, `android`, `google-sheets`, `offline-first`, `privacy-first`, `open-source`, `money-management`, `bill-reminder`, `net-worth`
  - Upload `assets/og-image.png` as the repository social preview
  - Pin both repositories on your GitHub profile
- [ ] Link to FinTrack from your developer site (https://dev-nkp.github.io/), GitHub profile, LinkedIn and any social profiles
- [ ] Publish on open-source and Android directories: AlternativeTo, Product Hunt (at launch), Indie Hackers, Reddit communities for Android apps and personal finance (follow each community's self-promotion rules)
- [ ] Write 2 or 3 articles (dev.to, Medium, Hashnode) such as "How I built a finance app that stores data in Google Sheets", linking to the site
- [ ] Ask early users for genuine reviews once the Play listing exists

## 6. Consider a custom domain

A `*.pages.dev` address works, but a custom domain (for example `getfintrack.app`) builds brand authority and keeps your rankings if you ever move hosts.

- [ ] Add the domain in Cloudflare Pages, then change `DOMAIN` in `tools/build_site.py` and rebuild
- [ ] Update the `_headers` preview rule hostname
- [ ] Redirect the old `pages.dev` URLs to the new domain with a 301 and move the Search Console property using Change of Address

## 7. Ongoing

- [ ] Review Search Console monthly: queries, pages, indexing errors
- [ ] Add content that answers real searches (guides, release notes) and link it from the main pages
- [ ] Update `LASTMOD` in `tools/build_site.py` whenever a page changes, then rebuild
- [ ] Keep Lighthouse scores high when adding images or scripts
- [ ] Do not add fake reviews or ratings. Only add `aggregateRating` schema when you have real, visible reviews

## 8. Housekeeping before making the repository public

- [ ] Add a `LICENSE` file (for example MIT) so others know how they may reuse the code
- [ ] Check that no secrets or private notes are committed
- [ ] Confirm the GitHub Issues tab is enabled (the website links to `/issues`)
