"""Paste your search-console verification codes into the site (no rebuild needed).

Usage (use only the flags you have):
  python tools/set_verification.py --google CODE --bing CODE --bing-xml CODE --yandex CODE --baidu CODE --naver CODE --pinterest CODE --facebook CODE

It updates every *.html page, BingSiteAuth.xml AND the VERIFY block in tools/build_site.py,
so the codes also survive a later `python tools/build_site.py`.
"""
import argparse, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
MAP = {
    'google': 'REPLACE_WITH_GOOGLE_VERIFICATION_CODE',
    'bing': 'REPLACE_WITH_BING_VERIFICATION_CODE',
    'bing_xml': 'REPLACE_WITH_BING_XML_AUTH_CODE',
    'yandex': 'REPLACE_WITH_YANDEX_VERIFICATION_CODE',
    'baidu': 'REPLACE_WITH_BAIDU_VERIFICATION_CODE',
    'naver': 'REPLACE_WITH_NAVER_VERIFICATION_CODE',
    'pinterest': 'REPLACE_WITH_PINTEREST_VERIFICATION_CODE',
    'facebook': 'REPLACE_WITH_FACEBOOK_VERIFICATION_CODE',
}
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for k in MAP: ap.add_argument('--' + k.replace('_', '-'), help=f'{k} verification code')
args = vars(ap.parse_args())
pairs = [(MAP[k], v.strip()) for k, v in args.items() if v]
if not pairs: ap.error('give at least one code')
files = list(root.glob('*.html')) + [root / 'BingSiteAuth.xml', root / 'tools' / 'build_site.py']
n = 0
for p in files:
    if not p.exists(): continue
    s = p.read_text(encoding='utf-8'); t = s
    for old, new in pairs: t = t.replace(old, new)
    if t != s: p.write_text(t, encoding='utf-8'); n += 1
print('updated', n, 'files')
