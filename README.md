# FinTrack website
Plain HTML, CSS and JavaScript (no build step needed to host). Pages: Home, Features, How it works, Security, FAQ, Support, About, Privacy policy, Terms, Delete your data.

## Make it yours (2 minutes)
```
python tools/set_site.py --domain your-domain.com --email support@your-domain.com --name "Your Name or Company" --country "Bangladesh"
```
This replaces every placeholder (domain, email, publisher name, governing law) in all pages and the sitemap. Open each page once to check. To rebuild the pages from scratch: `python tools/build_site.py` (then run set_site again).

## Publish (any one of these)
- **Cloudflare Pages / Netlify / GitHub Pages:** upload this folder as the site root (no build command, output directory = `/`). Add your custom domain.
- **Any web hosting:** upload the files to `public_html`.
Use HTTPS. Then verify the domain in Google Search Console (docs/GOOGLE_VERIFICATION.md in the app project).

## Before submitting to Google
- Homepage, privacy policy and terms must be reachable without login on YOUR domain.
- Add the real Play Store link: in `tools/build_site.py` replace the "Google Play (coming soon)" button with Google's official badge and your listing URL, then rebuild.
- Add real app screenshots to the Features page if you wish (the phone mockups are illustrations).

## Brand
Logo files are in `assets/` (same logo as the app). Colours: midnight `#070B14`, electric blue `#2F6BFF`, sunset orange `#FF7A2F`.
