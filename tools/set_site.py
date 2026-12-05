"""Replace the placeholders in the built site with your real details.
Usage: python tools/set_site.py --domain example.com --email support@example.com --name "Your Name or Company" --country "Bangladesh"
Run again any time (it replaces placeholders only once, so keep the original build with: python tools/build_site.py)."""
import argparse, pathlib
ap = argparse.ArgumentParser(); ap.add_argument('--domain', required=True); ap.add_argument('--email', required=True); ap.add_argument('--name', required=True); ap.add_argument('--country', default='[Your country or state]')
a = ap.parse_args(); root = pathlib.Path(__file__).resolve().parent.parent
domain = a.domain if a.domain.startswith('http') else f'https://{a.domain}'
pairs = [('https://YOUR-DOMAIN.com', domain.rstrip('/')), ('support@YOUR-DOMAIN.com', a.email), ('[Publisher name]', a.name), ('[Your country or state]', a.country)]
n = 0
for p in list(root.glob('*.html')) + [root / 'sitemap.xml', root / 'robots.txt']:
    s = p.read_text(encoding='utf-8'); t = s
    for x, y in pairs: t = t.replace(x, y)
    if t != s: p.write_text(t, encoding='utf-8'); n += 1
print('updated', n, 'files')
