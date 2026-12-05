# FinTrack Website: Official Site for the Private Expense Tracker & Budget App

[![Live website](https://img.shields.io/badge/website-getfintrack.pages.dev-2F6BFF?style=flat-square)](https://getfintrack.pages.dev/)
[![Hosted on Cloudflare Pages](https://img.shields.io/badge/hosted%20on-Cloudflare%20Pages-FF7A2F?style=flat-square)](https://pages.cloudflare.com/)
[![FinTrack app source](https://img.shields.io/badge/app%20source-FinTrack--App-070B14?style=flat-square&logo=github)](https://github.com/DEV-NKP/FinTrack-App)
[![SEO ready](https://img.shields.io/badge/SEO-schema%20%7C%20sitemap%20%7C%20Open%20Graph-34D399?style=flat-square)](#seo-features)
[![No ads, no trackers](https://img.shields.io/badge/no%20ads-no%20trackers-8E4EC6?style=flat-square)](https://getfintrack.pages.dev/privacy)

This repository contains the source of the **[FinTrack website](https://getfintrack.pages.dev/)**, the home of **FinTrack**: a free, privacy-first **personal finance app for Android** that works as an **expense tracker, budget planner, bill reminder and net worth tracker** and saves every entry in a **Google Sheet in your own Google Drive**. No ads, no tracking, no FinTrack servers, and it works offline.

> **Your money. Your Google Sheet.**

- Website: <https://getfintrack.pages.dev/>
- Android app source code: <https://github.com/DEV-NKP/FinTrack-App>
- Contact: <niloykanti.paul2017@gmail.com>
- Developer: [Niloy Kanti Paul](https://dev-nkp.github.io/)

## Table of contents

- [About FinTrack](#about-fintrack)
- [Website pages](#website-pages)
- [SEO features](#seo-features)
- [Tech stack](#tech-stack)
- [Project structure](#project-structure)
- [Run it locally](#run-it-locally)
- [Customize and rebuild](#customize-and-rebuild)
- [Search console verification](#search-console-verification)
- [Deploy to Cloudflare Pages](#deploy-to-cloudflare-pages)
- [Accessibility and performance](#accessibility-and-performance)
- [Contributing](#contributing)
- [Related projects](#related-projects)
- [Contact](#contact)

## About FinTrack

FinTrack is an **open-source expense tracker and budget app** designed for people who want a calm, private way to manage money:

- **Your Google Sheet is the database.** Data lives in your own Drive, so you can open, export or delete it at any time.
- **Budgets, bills and goals.** Monthly category budgets, recurring bills, loan EMIs, DPS, FDR, Sanchayapatra and savings goals.
- **Smart alerts and a money calendar.** Build your own alert rules and see pay days, bills and maturities on one calendar.
- **Reports and forecasts.** Monthly to fiscal-year reports, a daily spending heatmap, a 90-day cash forecast and a health score.
- **Offline first.** Add and edit transactions without internet and sync automatically later.
- **For every age.** Simple mode with large buttons for children and seniors, dark and light themes, lakh and crore grouping, bKash, Nagad and Rocket support.
- **Open source.** Read the [app code on GitHub](https://github.com/DEV-NKP/FinTrack-App).

Google Play listing: coming soon.

## Website pages

| Page | URL | Purpose |
| --- | --- | --- |
| Home | [/](https://getfintrack.pages.dev/) | What FinTrack is, who it is for, comparison, FAQ |
| Features | [/features](https://getfintrack.pages.dev/features) | Every feature plus quick facts |
| How it works | [/how-it-works](https://getfintrack.pages.dev/how-it-works) | Data flow, offline sync, Google Sheet structure |
| Security | [/security](https://getfintrack.pages.dev/security) | Permissions, Limited Use, app lock |
| Open source | [/open-source](https://getfintrack.pages.dev/open-source) | App repository and how to contribute |
| FAQ | [/faq](https://getfintrack.pages.dev/faq) | 21 questions and answers |
| Support | [/support](https://getfintrack.pages.dev/support) | Troubleshooting and contact |
| About | [/about](https://getfintrack.pages.dev/about) | Principles and developer |
| Privacy policy | [/privacy](https://getfintrack.pages.dev/privacy) | Google API Limited Use disclosure |
| Terms of service | [/terms](https://getfintrack.pages.dev/terms) | Usage terms |
| Delete your data | [/delete-data](https://getfintrack.pages.dev/delete-data) | Data deletion options |

## SEO features

This site is built to be found for searches such as *personal finance app*, *expense tracker*, *budget planner*, *Google Sheets expense tracker*, *offline expense tracker*, *bill reminder app*, *net worth tracker* and *open source finance app*.

**On-page**
- One unique `<title>` (60 characters or fewer) and meta description (about 150 characters) per page
- One `<h1>` per page, a logical heading outline, descriptive anchor text and breadcrumb navigation
- A "Keep exploring" internal-linking block on every inner page, plus a "Jump to" table of contents on Features
- Definition-style "What is FinTrack?" content, a use-case section, a comparison table, quick facts and a 21-question FAQ for featured snippets and AI answers

**Structured data (JSON-LD)**
- `Organization`, `WebSite`, `Person` (developer), `WebPage` / `AboutPage` / `ContactPage`, `BreadcrumbList`
- `MobileApplication` with `featureList` and a free `Offer`
- `FAQPage` (home and FAQ), `HowTo` (how it works) and `SoftwareSourceCode` (open source)

**Technical**
- Clean canonical URLs (`/features`, not `/features.html`), self-referencing `hreflang` and `x-default`
- Open Graph and Twitter card tags with a 1200 x 630 social image, plus image alt text
- `sitemap.xml` with `lastmod`, `changefreq`, `priority` and an image entry, and a `robots.txt` that links the sitemap
- Webmaster verification tags for Google, Bing, Yandex, Baidu, Naver, Pinterest and Facebook
- `site.webmanifest`, `browserconfig.xml`, `favicon.ico`, PNG and SVG icons, maskable icon
- `llms.txt`, `humans.txt` and `.well-known/security.txt`
- Security and caching headers (`_headers`), friendly redirects (`_redirects`) and `noindex` for preview deployments
- A real 404 page that is `noindex` and links to the main pages

See [`SEO-CHECKLIST.md`](SEO-CHECKLIST.md) for the post-launch steps (Search Console, Bing Webmaster Tools, testing tools, backlinks).

## Tech stack

Plain **HTML, CSS and JavaScript** with no framework and no third-party requests. Pages are generated by a small Python script (`tools/build_site.py`, standard library only) so titles, metadata, schema and links stay consistent across every page.

## Project structure

```text
.
├── index.html, features.html, how-it-works.html, security.html,
│   open-source.html, faq.html, support.html, about.html,
│   privacy.html, terms.html, delete-data.html, 404.html   # generated pages
├── css/style.css            # design system, dark and light themes
├── js/main.js               # theme toggle, mobile menu, reveal animation
├── assets/                  # logo, favicons, icons, Open Graph image
├── sitemap.xml  robots.txt  llms.txt  humans.txt
├── site.webmanifest  browserconfig.xml  BingSiteAuth.xml  favicon.ico
├── _headers  _redirects     # Cloudflare Pages configuration
├── .well-known/security.txt
├── tools/
│   ├── build_site.py        # regenerates all pages and SEO files
│   └── set_verification.py  # pastes search console codes into the site
├── CONFIG.md
├── SEO-CHECKLIST.md
└── README.md
```

## Run it locally

Internal links use clean, root-relative URLs (`/features`), so preview the site with a server that understands them. Cloudflare's Wrangler does:

```bash
git clone https://github.com/DEV-NKP/FinTrack-Website.git
cd FinTrack-Website
npx wrangler pages dev .
```

Then open the address Wrangler prints (usually <http://localhost:8788>). A plain `python -m http.server` also works for the home page and assets, but `/features`-style links need `.html` to be added by hand.

## Customize and rebuild

Edit the constants at the top of [`tools/build_site.py`](tools/build_site.py) (domain, email, developer name, repository link, dates), edit page text in the same file, then rebuild:

```bash
python3 tools/build_site.py
```

This rewrites every page, the sitemap, `robots.txt`, the manifest and the other generated files. Update `LASTMOD` in the script when content changes so the sitemap stays accurate.

## Search console verification

The pages ship with verification meta tags that contain placeholders. Paste your real codes with one command:

```bash
python3 tools/set_verification.py --google YOUR_CODE --bing YOUR_CODE --yandex YOUR_CODE
```

Supported flags: `--google`, `--bing`, `--bing-xml`, `--yandex`, `--baidu`, `--naver`, `--pinterest`, `--facebook`. Details are in [`CONFIG.md`](CONFIG.md).

## Deploy to Cloudflare Pages

1. Push this repository to GitHub.
2. In Cloudflare, go to **Workers & Pages**, then **Create**, then **Pages**, then **Connect to Git** and choose the repository.
3. Set **Build command** to empty and **Build output directory** to `/`.
4. Deploy. The site is served at `https://<project>.pages.dev` (this project uses `https://getfintrack.pages.dev/`).
5. If you add a custom domain later, change `DOMAIN` in `tools/build_site.py`, rebuild, and update `_headers` accordingly.

## Accessibility and performance

- Skip link, visible focus styles, semantic landmarks, labelled controls and `prefers-reduced-motion` support
- Dark and light themes with accessible contrast, plus a no-JavaScript fallback for animated sections
- Zero third-party requests, system fonts, small CSS and JS, explicit image sizes and print styles

## Contributing

Found a typo, broken link or accessibility problem? Open an issue or a pull request. For the app itself, use the [FinTrack-App repository](https://github.com/DEV-NKP/FinTrack-App). Please never post passwords, tokens or real financial details in public issues.

## Related projects

- **[FinTrack App](https://github.com/DEV-NKP/FinTrack-App)**: the open-source Android personal finance app
- **[FinTrack website](https://getfintrack.pages.dev/)**: this site, live

## Contact

Questions, feedback or security reports: <niloykanti.paul2017@gmail.com>

Built and maintained by [Niloy Kanti Paul](https://dev-nkp.github.io/).

---

<sub>Keywords: personal finance app, expense tracker, budget planner, Google Sheets expense tracker, offline expense tracker, bill reminder, net worth tracker, savings goals, open source finance app, Android, taka, bKash, privacy-first.</sub>
