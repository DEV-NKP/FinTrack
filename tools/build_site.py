"""Builds the static FinTrack website (multi-page HTML/CSS/JS) with full SEO markup.
Run: python tools/build_site.py   (edit the constants at the top first if details change)."""
import os, html, datetime, json, re
OUT = os.path.join(os.path.dirname(__file__), '..')

# ---------------------------------------------------------------- site config
DOMAIN = 'https://getfintrack.pages.dev'
EMAIL = 'niloykanti.paul2017@gmail.com'
NAME = 'Niloy Kanti Paul'
DEV_URL = 'https://dev-nkp.github.io/'
GITHUB_PROFILE = 'https://github.com/DEV-NKP'
REPO_APP = 'https://github.com/DEV-NKP/FinTrack-App'
COUNTRY = 'Bangladesh'
SITE_NAME = 'FinTrack'
TAGLINE = 'Your money. Your Google Sheet.'
UPDATED = 'December 2026'
PUBLISHED = '2026-12-04'
LASTMOD = '2026-12-05'

# Search-console / webmaster verification tags. Replace each placeholder with the
# code from the matching console (see CONFIG.md), or run tools/set_verification.py.
VERIFY = {
    'google-site-verification': 'REPLACE_WITH_GOOGLE_VERIFICATION_CODE',
    'msvalidate.01': 'REPLACE_WITH_BING_VERIFICATION_CODE',
    'yandex-verification': 'REPLACE_WITH_YANDEX_VERIFICATION_CODE',
    'baidu-site-verification': 'REPLACE_WITH_BAIDU_VERIFICATION_CODE',
    'naver-site-verification': 'REPLACE_WITH_NAVER_VERIFICATION_CODE',
    'p:domain_verify': 'REPLACE_WITH_PINTEREST_VERIFICATION_CODE',
    'facebook-domain-verification': 'REPLACE_WITH_FACEBOOK_VERIFICATION_CODE',
}

ICONS = {
 'wallet': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M3 10V6a2 2 0 0 1 2-2h12v3"/><circle cx="16.5" cy="13.5" r="1"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'lock': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'bell': '<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/>',
 'sheet': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
 'wifioff': '<path d="M2 8.8a15 15 0 0 1 4-2.5M22 8.8a15 15 0 0 0-8.5-3.7M5 12.9a10 10 0 0 1 5-2.6M19 12.9a10 10 0 0 0-2.3-1.6M8.5 16.4a5 5 0 0 1 7 0M12 20h.01M2 2l20 20"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c3 0 5 2 5 5"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'check': '<path d="M5 13l4 4L19 7"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'trend': '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
 'text': '<path d="M4 7V5h16v2M9 19h6M12 5v14"/>',
 'moon': '<path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'play': '<path d="M6 4l14 8-14 8z"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10"/>',
 'pie': '<path d="M21 12A9 9 0 1 1 12 3v9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
 'sprout': '<path d="M12 21v-9M12 12c0-4 3-6 7-6 0 4-3 6-7 6zM12 14c0-3-2-5-6-5 0 3 2 5 6 5z"/>',
 'bank': '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
 'cash': '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 10v.01M18 14v.01"/>',
 'bulb': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>',
 'code': '<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 4l-4 16"/>',
 'sliders': '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
}
def ic(n, cls='icon'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[n]}</svg>'
def badge(n, color='#2F6BFF'): return f'<div class="badge" style="--c:{color}">{ic(n)}</div>'

NAV = [('index.html', 'Home'), ('features.html', 'Features'), ('how-it-works.html', 'How it works'), ('security.html', 'Security'), ('faq.html', 'FAQ'), ('support.html', 'Support')]

def path(f): return '/' if f == 'index.html' else '/' + f[:-5]
def url(f): return DOMAIN + path(f)

OG = DOMAIN + '/assets/og-image.png'
OG_ALT = 'FinTrack logo: a rising chart with the tagline Your money. Your Google Sheet.'
ORG_ID, SITE_ID, PERSON_ID, APP_ID = DOMAIN + '/#organization', DOMAIN + '/#website', DOMAIN + '/#developer', DOMAIN + '/#app'
KEYWORDS = ('FinTrack, personal finance app, expense tracker, budget planner, Google Sheets expense tracker, '
            'bill reminder app, net worth tracker, savings goals app, offline expense tracker, private finance app, '
            'open source finance app, Android finance app, taka expense tracker, bKash expense tracker')

# Per-page SEO data: title (<=60 chars), description (<=160), short card text, schema type.
META = {
 'index.html': dict(name='Home', title='FinTrack: Expense Tracker & Budget App with Google Sheets',
   desc='FinTrack is a free, private expense tracker and budget planner for Android. Track spending, bills, goals and net worth in your own Google Sheet. No ads.',
   short='Free private finance app that saves everything in your own Google Sheet.', type='WebPage'),
 'features.html': dict(name='Features', title='FinTrack Features: Budgets, Bills, Goals, Alerts & Reports',
   desc='Explore every FinTrack feature: expense tracking, budgets, bill reminders, savings goals, loans, investments, net worth, smart alerts, forecasts and reports.',
   short='Budgets, bills, goals, investments, alerts, reports and more.', type='WebPage',
   kw='finance app features, budget planner, bill reminder, savings goals, net worth tracker, cash flow forecast, expense reports'),
 'how-it-works.html': dict(name='How it works', title='How FinTrack Works: Direct Google Sheets Sync, No Server',
   desc='See how FinTrack uses your own Google Sheet as its only database: sign in, record entries offline, sync automatically and open your data any time.',
   short='Your phone talks straight to your own Google Sheet. No server in the middle.', type='WebPage',
   kw='how FinTrack works, Google Sheets finance app, offline expense tracker, expense tracker without server'),
 'security.html': dict(name='Security', title='FinTrack Security & Privacy: No Servers, Minimal Permissions',
   desc='How FinTrack protects your financial data: no servers, a direct connection to Google, minimal permissions, optional app lock and full control over deletion.',
   short='No servers, minimal Google permissions, app lock and full control.', type='WebPage',
   kw='private finance app, secure expense tracker, no ads finance app, Google API Limited Use, app lock finance app'),
 'open-source.html': dict(name='Open source', title='FinTrack Open Source: Free Finance App Code on GitHub',
   desc='FinTrack is an open-source personal finance app. Read the Android source code on GitHub, check how your data is handled, report issues and contribute.',
   short='Read the app code on GitHub, report issues and contribute.', type='WebPage',
   kw='open source finance app, open source expense tracker, FinTrack GitHub, Android finance app source code'),
 'faq.html': dict(name='FAQ', title='FinTrack FAQ: Offline Use, Data Storage, Permissions & More',
   desc='Answers to common FinTrack questions: is it free, where data is stored, offline use, Google permissions, open source, children and seniors, and deleting data.',
   short='Answers about data, permissions, offline use and more.', type='WebPage',
   kw='FinTrack FAQ, expense tracker questions, is FinTrack free, is FinTrack safe, FinTrack offline'),
 'support.html': dict(name='Support', title='FinTrack Support: Help, Troubleshooting & Contact',
   desc='Get help with FinTrack. Fix sign-in, sync and notification problems, contact the developer by email and learn how to report a bug or suggest a feature.',
   short='Fix common problems or contact the developer.', type='ContactPage',
   kw='FinTrack support, FinTrack help, contact FinTrack, report a bug'),
 'about.html': dict(name='About', title='About FinTrack: Privacy-First Personal Finance App',
   desc='About FinTrack and why it keeps your money data in your own Google Sheet. Meet the principles behind the app and its developer, Niloy Kanti Paul.',
   short='Why FinTrack exists and who builds it.', type='AboutPage',
   kw='about FinTrack, Niloy Kanti Paul, privacy first finance app developer'),
 'privacy.html': dict(name='Privacy policy', title='FinTrack Privacy Policy: We Never Collect Your Data',
   desc='FinTrack privacy policy: we do not collect or store your financial data. It stays in your own Google Sheet. Includes the Google API Limited Use disclosure.',
   short='We do not collect, sell or share your data.', type='WebPage', kw='FinTrack privacy policy, finance app privacy'),
 'terms.html': dict(name='Terms of service', title='FinTrack Terms of Service and Conditions of Use',
   desc='Read the FinTrack terms of service: what the app is, your responsibilities, acceptable use, availability, liability and governing law.',
   short='The rules for using FinTrack.', type='WebPage', kw='FinTrack terms of service'),
 'delete-data.html': dict(name='Delete your data', title='Delete Your FinTrack Data: Wipe App, Revoke Google Access',
   desc='How to delete your FinTrack data: wipe the app from your phone, revoke Google access, delete your Google Sheet or uninstall. FinTrack keeps no server copy.',
   short='Wipe the app, revoke access or delete your Sheet.', type='WebPage', kw='delete FinTrack data, revoke Google access, delete Google Sheet'),
 '404.html': dict(name='Page not found', title='Page Not Found (404) | FinTrack',
   desc='The page you are looking for does not exist. Explore FinTrack features, security, FAQ or open-source code instead.',
   short='', type='WebPage'),
}
RELATED = {
 'features.html': ['how-it-works.html', 'security.html', 'open-source.html', 'faq.html'],
 'how-it-works.html': ['features.html', 'security.html', 'open-source.html', 'faq.html'],
 'security.html': ['privacy.html', 'delete-data.html', 'open-source.html', 'faq.html'],
 'open-source.html': ['features.html', 'security.html', 'how-it-works.html', 'support.html'],
 'faq.html': ['features.html', 'support.html', 'security.html', 'open-source.html'],
 'support.html': ['faq.html', 'delete-data.html', 'open-source.html', 'about.html'],
 'about.html': ['features.html', 'open-source.html', 'security.html', 'support.html'],
 'privacy.html': ['security.html', 'delete-data.html', 'terms.html', 'support.html'],
 'terms.html': ['privacy.html', 'delete-data.html', 'support.html', 'about.html'],
 'delete-data.html': ['privacy.html', 'security.html', 'support.html', 'faq.html'],
}
HOW_STEPS = [
 ('Sign in with Google', 'Approve access once. FinTrack first looks for a FinTrack Sheet you already have in your Drive and only offers to create a new one from the template if none exists.'),
 ('Quick setup', 'Choose Simple, Standard or Advanced mode, enter your balances and optionally your salary.'),
 ('Record your money', 'Entries are saved on your phone instantly and written to the Sheet. Offline entries wait safely and sync later.'),
 ('See the whole picture', 'Home, calendar, budgets, reports and alerts are calculated on your phone from your Sheet.'),
 ('Open your Sheet anytime', 'Everything is also visible in Google Sheets. Edit there if you like and the app picks it up.'),
]

def jd(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def ld_graph(fname):
    m, c = META[fname], url(fname)
    person = {'@type': 'Person', '@id': PERSON_ID, 'name': NAME, 'url': DEV_URL, 'jobTitle': 'Software developer', 'sameAs': [DEV_URL, GITHUB_PROFILE]}
    org = {'@type': 'Organization', '@id': ORG_ID, 'name': SITE_NAME, 'url': DOMAIN + '/', 'email': EMAIL, 'slogan': TAGLINE,
           'logo': {'@type': 'ImageObject', '@id': DOMAIN + '/#logo', 'url': DOMAIN + '/assets/logo-512.png', 'width': 512, 'height': 512, 'caption': SITE_NAME},
           'founder': {'@id': PERSON_ID}, 'sameAs': [DEV_URL, REPO_APP],
           'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': EMAIL, 'availableLanguage': 'English'}}
    site = {'@type': 'WebSite', '@id': SITE_ID, 'url': DOMAIN + '/', 'name': SITE_NAME, 'alternateName': 'FinTrack Personal Finance App',
            'description': 'Free, private personal finance app that stores your data in your own Google Sheet.', 'inLanguage': 'en',
            'publisher': {'@id': ORG_ID}}
    app = {'@type': ['MobileApplication', 'SoftwareApplication'], '@id': APP_ID, 'name': SITE_NAME, 'url': DOMAIN + '/',
           'description': 'Free, private personal finance app for Android: expense tracker, budget planner, bill reminder and net worth tracker that stores your data in your own Google Sheet.',
           'operatingSystem': 'Android', 'applicationCategory': 'FinanceApplication', 'applicationSubCategory': 'Personal finance',
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'isAccessibleForFree': True,
           'image': OG, 'inLanguage': 'en', 'author': {'@id': PERSON_ID}, 'publisher': {'@id': ORG_ID},
           'softwareHelp': {'@type': 'CreativeWork', 'url': url('support.html')}, 'sameAs': [REPO_APP],
           'featureList': [f[2] for f in FEATURES]}
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'}]
    if fname != 'index.html': crumbs.append({'@type': 'ListItem', 'position': 2, 'name': m['name'], 'item': c})
    web = {'@type': m['type'], '@id': c + '#webpage', 'url': c, 'name': m['title'], 'description': m['desc'], 'inLanguage': 'en',
           'isPartOf': {'@id': SITE_ID}, 'primaryImageOfPage': {'@type': 'ImageObject', 'url': OG, 'width': 1200, 'height': 630},
           'breadcrumb': {'@id': c + '#breadcrumb'}, 'datePublished': PUBLISHED, 'dateModified': LASTMOD}
    g = [org, site, person]
    if fname in ('index.html', 'features.html'):
        g.append(app); web['about'] = {'@id': APP_ID}
    g += [web, {'@type': 'BreadcrumbList', '@id': c + '#breadcrumb', 'itemListElement': crumbs}]
    qa = lambda items: {'@type': 'FAQPage', '@id': c + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}
    if fname == 'index.html': g.append(qa(FAQ[:5]))
    if fname == 'faq.html': g.append(qa(FAQ))
    if fname == 'how-it-works.html':
        g.append({'@type': 'HowTo', '@id': c + '#howto', 'name': 'How to start tracking your money with FinTrack', 'description': m['desc'],
                  'totalTime': 'PT2M', 'tool': [{'@type': 'HowToTool', 'name': 'Android phone'}, {'@type': 'HowToTool', 'name': 'Google account'}],
                  'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': n, 'text': t, 'url': f'{c}#step-{i + 1}'} for i, (n, t) in enumerate(HOW_STEPS)]})
    if fname == 'open-source.html':
        g.append({'@type': 'SoftwareSourceCode', '@id': c + '#code', 'name': 'FinTrack App source code', 'codeRepository': REPO_APP, 'url': REPO_APP,
                  'description': 'Public source code of the FinTrack Android personal finance app.', 'author': {'@id': PERSON_ID}, 'targetProduct': {'@id': APP_ID}})
    return '<script type="application/ld+json">' + jd({'@context': 'https://schema.org', '@graph': g}) + '</script>'

def fix_links(s):
    """Turn file-style links into clean, root-relative URLs (Cloudflare Pages serves /features for features.html)."""
    s = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="/' + (m.group(1) or '') + '"', s)
    s = re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: 'href="/' + m.group(1) + (m.group(2) or '') + '"', s)
    for d in ('assets', 'css', 'js'):
        s = s.replace(f'href="{d}/', f'href="/{d}/').replace(f'src="{d}/', f'src="/{d}/')
    return s

def crumbs_html(fname):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">{html.escape(META[fname]["name"])}</li></ol></nav>'

def related_html(fname):
    items = RELATED.get(fname)
    if not items: return ''
    cards = ''.join(f'<a class="card rel" href="{path(f)}"><h3>{META[f]["name"]}</h3><p>{META[f]["short"]}</p></a>' for f in items)
    return f'<section><div class="container"><h2 class="center">Keep exploring FinTrack</h2><div class="cards">{cards}</div></div></section>'

def page(fname, title, desc, body, head_extra='', current=None):
    m = META[fname]; title, desc = m['title'], m['desc']
    kw = KEYWORDS + (', ' + m['kw'] if m.get('kw') else '')
    c, noindex = url(fname), fname == '404.html'
    nav = ''.join(f'<li><a href="{path(h)}"{" aria-current=\"page\"" if h == (current or fname) else ""}>{t}</a></li>' for h, t in NAV)
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'
    bots = '' if noindex else f'<meta name="googlebot" content="{robots}"><meta name="bingbot" content="{robots}">'
    verify = ''.join(f'<meta name="{k}" content="{v}">' for k, v in VERIFY.items())
    canon = '' if noindex else f'<link rel="canonical" href="{c}"><link rel="alternate" hreflang="en" href="{c}"><link rel="alternate" hreflang="x-default" href="{c}">'
    t, d = html.escape(title), html.escape(desc)
    og_url = '' if noindex else f'<meta property="og:url" content="{c}">'
    schema = '' if noindex else ld_graph(fname)
    if not noindex and fname != 'index.html': body = body.replace('<div class="page-head"><div class="container">', '<div class="page-head"><div class="container">' + crumbs_html(fname), 1)
    out = f'''<!DOCTYPE html>
<html lang="en" data-theme="dark"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t}</title><meta name="description" content="{d}"><meta name="keywords" content="{html.escape(kw)}">
<meta name="robots" content="{robots}">{bots}
{canon}
<meta name="author" content="{NAME}"><link rel="author" href="{DEV_URL}"><link rel="me" href="{DEV_URL}"><meta name="publisher" content="{SITE_NAME}"><meta name="copyright" content="{SITE_NAME}">
<meta name="application-name" content="{SITE_NAME}"><meta name="apple-mobile-web-app-title" content="{SITE_NAME}"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="format-detection" content="telephone=no"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#070B14" media="(prefers-color-scheme: dark)"><meta name="theme-color" content="#F3F6FC" media="(prefers-color-scheme: light)"><meta name="msapplication-TileColor" content="#070B14"><meta name="msapplication-config" content="/browserconfig.xml">
{verify}
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE_NAME}"><meta property="og:locale" content="en_US">{og_url}<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:image" content="{OG}"><meta property="og:image:secure_url" content="{OG}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{OG}"><meta name="twitter:image:alt" content="{OG_ALT}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml" sizes="any"><link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32"><link rel="icon" href="/assets/favicon-16.png" type="image/png" sizes="16x16"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="/site.webmanifest"><link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml"><link rel="alternate" type="text/plain" title="LLMs.txt" href="/llms.txt">
<link rel="stylesheet" href="css/style.css"><script src="js/main.js"></script><noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
{schema}{head_extra}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="container nav">
<a class="brand" href="index.html" aria-label="FinTrack home"><img src="assets/logo-icon.svg" alt="" width="38" height="38">FinTrack</a>
<nav aria-label="Main"><ul id="nav-list">{nav}</ul></nav>
<div class="nav-actions"><button class="icon-btn" id="theme-toggle" aria-label="Switch between dark and light theme" aria-pressed="false">{ic('moon')}</button>
<a class="btn" href="index.html#get">Get the app</a><button class="icon-btn menu-btn" id="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav-list">{ic('menu')}</button></div>
</div></header>
<main id="main">{body}{related_html(fname)}</main>
<footer class="site"><div class="container"><div class="fgrid">
<div><a class="brand" href="index.html"><img src="assets/logo-icon.svg" alt="" width="38" height="38">FinTrack</a><p style="color:var(--muted);max-width:34ch">Your money. Your Google Sheet. A private, open-source personal finance app for everyone.</p></div>
<div><h4>Product</h4><ul><li><a href="features.html">Features</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="security.html">Security</a></li><li><a href="faq.html">FAQ</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About</a></li><li><a href="open-source.html">Open source</a></li><li><a href="{REPO_APP}" rel="noopener">GitHub</a></li><li><a href="support.html">Support</a></li><li><a href="mailto:{EMAIL}">Contact</a></li></ul></div>
<div><h4>Legal</h4><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms of service</a></li><li><a href="delete-data.html">Delete your data</a></li></ul></div>
</div><div class="legal"><div class="legal-row"><p>&copy; <span id="year">2026</span> FinTrack. All rights reserved.</p><p class="dev">Developed by <a href="{DEV_URL}" rel="author me noopener" target="_blank" aria-label="Developed by {NAME} (opens developer profile in a new tab)">{NAME}</a></p></div>
<p class="disclaimer">FinTrack's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy#additional_requirements_for_specific_api_scopes" rel="noopener">Google API Services User Data Policy</a>, including the Limited Use requirements. FinTrack is not affiliated with or endorsed by Google. Google Sheets, Google Drive and Google Play are trademarks of Google LLC.</p></div></div></footer>
</body></html>'''
    return fix_links(out)

def hero_phone():
    s = lambda n: f'<svg class="icon" style="width:16px;height:16px" viewBox="0 0 24 24">{ICONS[n]}</svg>'
    return f'''<div class="phones" role="img" aria-label="Screens of the FinTrack app showing a home dashboard and budgets">
<div class="phone p1"><div class="screen"><div class="row"><b style="font-size:15px">Good evening</b><span class="muted">FinTrack</span></div>
<div class="hero-card"><div style="opacity:.85;font-size:10px">NET WORTH</div><div class="big">৳12,45,300</div><div style="opacity:.85;margin-top:4px">Cash &amp; bank ৳3.6L · Invested ৳12.5L · Loans -৳3.6L</div></div>
<div class="qa"><div><i style="background:#34D39926;color:#34D399">{s('plus')}</i>Income</div><div><i style="background:#FB718526;color:#FB7185">{s('cash')}</i>Expense</div><div><i style="background:#38BDF826;color:#38BDF8">{s('trend')}</i>Transfer</div><div><i style="background:#A78BFA26;color:#A78BFA">{s('sprout')}</i>Invest</div></div>
<div class="tiles"><div class="tile"><span class="muted">Income</span><br><b style="color:#34D399;font-size:16px">৳1,03,000</b></div><div class="tile"><span class="muted">Expenses</span><br><b style="color:#FB7185;font-size:16px">৳68,589</b></div><div class="tile"><span class="muted">Left over</span><br><b style="font-size:16px">৳34,411</b></div><div class="tile"><span class="muted">Savings rate</span><br><b style="color:#34D399;font-size:16px">33.4%</b></div></div>
<div class="tile row"><div><span class="muted">NEXT PAYDAY</span><br><b>Salary · in 3 days</b></div><b style="color:#34D399">৳85,000</b></div>
<div class="fab">{s('plus')}</div><div class="tabbar">{s('home')}{s('chart')}{s('target')}{s('pie')}{s('menu')}</div></div></div>
<div class="phone p2"><div class="screen"><div class="row"><b style="font-size:15px">Budgets</b><span class="muted">December</span></div>
<div class="tile"><div class="row"><b>All budgets</b><span class="muted">61%</span></div><div class="bar" style="margin:8px 0"><b style="width:61%;background:#2F6BFF"></b></div><div class="row"><span>৳71,589</span><span class="muted">of ৳1,17,700</span></div></div>
<div class="tile"><div class="row"><b>Groceries</b><span style="color:#34D399">On track</span></div><div class="bar" style="margin:8px 0"><b style="width:58%;background:#20B26B"></b></div></div>
<div class="tile"><div class="row"><b>Dining out</b><span style="color:#FBBF24">Almost there</span></div><div class="bar" style="margin:8px 0"><b style="width:86%;background:#FBBF24"></b></div></div>
<div class="tile"><div class="row"><b>Shopping</b><span style="color:#FB7185">Over budget</span></div><div class="bar" style="margin:8px 0"><b style="width:100%;background:#FB7185"></b></div></div>
<div class="tile"><div class="row"><b>Bank charges</b><span class="muted">Hold ৳10,775</span></div><div class="bar" style="margin:8px 0"><b style="width:40%;background:#A78BFA"></b></div></div>
<div class="tabbar">{s('home')}{s('chart')}{s('target')}{s('pie')}{s('menu')}</div></div></div></div>'''

FEATURES = [
 ('sheet', '#34D399', 'Your Google Sheet is the database', 'Every entry lives in a Google Sheet in your own Drive. Open it any time, on any device. If you ever stop using the app, your data is already in a normal spreadsheet.'),
 ('wifioff', '#38BDF8', 'Works offline', 'Add transactions without internet. They are saved on your phone and sent to your Sheet automatically when you are back online.'),
 ('bell', '#FF7A2F', 'Smart alerts you design', 'Build rules like a board: "tell me when Cash goes below ৳500", "budget reaches 80%", "EMI due in 3 days", "no entries for 3 days".'),
 ('calendar', '#F5A524', 'Money calendar', 'Pay days, bills, EMIs, investment maturities and goal deadlines on one calendar, plus a clear list of what is coming in the next 30 days.'),
 ('target', '#8E4EC6', 'Yearly and quarterly costs, planned', 'Bank charges, insurance and annual fees stop being surprises. FinTrack shows how much to set aside each month and how much you should already hold.'),
 ('chart', '#2F6BFF', 'Reports and forecast', 'Monthly, quarterly, yearly and fiscal-year reports, category trends, a daily-spend heatmap, a 90-day cash forecast and an explainable health score.'),
 ('users', '#12B5A6', 'For every age', 'Simple mode with big buttons for kids and seniors, adjustable text size, dark and light themes, and short money lessons for every age group.'),
 ('code', '#A78BFA', 'Open source', "The app's source code is public on GitHub, so anyone can read how it works, report issues and suggest improvements."),
 ('bank', '#F5A524', 'Made for local money', 'Taka with lakh and crore grouping, bKash, Nagad and Rocket accounts, DPS, FDR, Sanchayapatra and a July to June fiscal year work out of the box.'),
 ('shield', '#34D399', 'Private by design', 'No servers, no ads, no tracking. Sign in with Google, optional app lock with fingerprint or face, and a one-tap switch to hide amounts.'),
]
def card(f): return f'<div class="card reveal">{badge(f[0], f[1])}<h3>{f[2]}</h3><p>{f[3]}</p></div>'

FAQ = [
 ('Is FinTrack free?', 'Yes. There are no ads and no subscriptions. Your data stays in your own Google account.'),
 ('Where is my data stored?', 'In a Google Sheet in your own Google Drive. FinTrack has no servers or database of its own, so we never receive your financial data.'),
 ('What happens if I get signed out?', 'Sign in again with the same Google account. FinTrack finds your existing Sheet and continues. It only offers to create a new Sheet if it cannot find one.'),
 ('Does it work without internet?', 'Yes for adding and editing transactions. They sync when you reconnect. Changes to other lists, such as accounts, need a connection.'),
 ('Why does Google show a permission screen?', 'FinTrack needs permission to read and edit the Google Sheet that holds your data, and to create that Sheet in your Drive. See the Security page for the exact reasons.'),
 ('Can I stop using the app and keep my data?', 'Yes. The Sheet is a normal spreadsheet with formulas, a dashboard and charts that keeps working without the app.'),
 ('Is it suitable for children and older people?', 'Yes. Simple mode shows only the basics with large buttons, text size can be increased, and Money basics explains ideas in plain language. Children should use it with a parent who manages the Google account.'),
 ('Does it read my SMS messages?', 'No. You can paste a bKash, Nagad, Rocket or bank message into the app and it fills in the entry for you. FinTrack never reads your inbox.'),
 ('How do notifications work?', 'You create the rules and they run on your phone. Nothing about your alerts is sent to any server.'),
 ('Can I change currency and number format?', 'Yes. Taka is the default with lakh and crore grouping. You can change the symbol, show decimals, use Bangla digits and set your fiscal-year start month.'),
 ('How do I delete my data?', 'See Delete your data. In short: use the in-app option to wipe the phone and sign out, then delete the Sheet in Google Drive if you want it gone.'),
 ('Is FinTrack open source?', 'Yes. The FinTrack app source code is public on GitHub, so anyone can read how it works, report issues and suggest improvements. See the Open source page for the repository link.'),
 ('Which phones does FinTrack support?', 'FinTrack is built for Android phones and is coming soon to Google Play. There is no iPhone version at this time.'),
 ('When will FinTrack be on Google Play?', 'FinTrack is coming soon to Google Play. This website will show the official Google Play button as soon as the listing is live.'),
 ('How is FinTrack different from other expense trackers?', 'Your records are saved in a Google Sheet in your own Drive instead of on our servers, there are no ads or tracking, it works offline, and it understands local money habits such as taka, lakh and crore, bKash and a fiscal year that starts in July.'),
 ('Can I use FinTrack as a budget planner?', 'Yes. Set a monthly budget for each category, get warnings before you overspend, and plan yearly and quarterly costs such as insurance and bank charges so they stop being surprises.'),
 ('Can I track loans, DPS and FDR?', 'Yes. FinTrack tracks loan EMIs and outstanding balances, plus DPS, FDR and Sanchayapatra with maturity dates and expected returns, and combines them into your net worth.'),
 ('Can I export my data?', 'Yes. Your Sheet can be downloaded from Google Drive as Excel or PDF, and the app can export your transactions as a CSV file.'),
 ('Does FinTrack sell my data or show ads?', 'No. FinTrack has no ads, does not sell data and has no servers that receive your financial data.'),
 ('Who makes FinTrack and how do I report a bug?', 'FinTrack is designed and developed by Niloy Kanti Paul. Email niloykanti.paul2017@gmail.com or open an issue on the GitHub repository to report a bug or suggest a feature.'),
 ('Is this financial advice?', 'No. FinTrack is a tracking and planning tool. Interest and tax figures are estimates and your bank statement is the final word.'),
]

USECASES = [
 ('users', '#12B5A6', 'Students and children', 'Simple mode with large buttons keeps pocket money and first savings easy to follow. Children should use it with a parent who manages the Google account.'),
 ('home', '#2F6BFF', 'Families and households', 'Track groceries, rent, utilities and school costs against monthly budgets, and see on the calendar which bills are due next.'),
 ('wallet', '#34D399', 'Salaried professionals', 'See your next payday, expected versus received salary, loan EMIs and how much is safe to spend today.'),
 ('chart', '#FF7A2F', 'Freelancers and side incomes', 'Record income as it arrives, compare it with what you expected and use the 90-day cash forecast to plan ahead.'),
 ('sprout', '#8E4EC6', 'Savers and investors', 'Follow DPS, FDR and Sanchayapatra maturities, expected returns, savings goals and your total net worth.'),
 ('bank', '#F5A524', 'Seniors and retirees', 'Large text, clear themes and a Simple mode keep pensions, bills and everyday spending easy to manage.'),
]
pages = {}
GET = f'''<div class="cta-row" id="get"><button type="button" class="btn accent big" disabled aria-disabled="true">{ic('play')} Google Play (coming soon)</button><a class="btn ghost big" href="features.html">See all features</a></div>
<p class="note">Android. Free. No ads. Sign in with Google to create or reconnect your own Sheet.</p>'''
pages['index.html'] = page('index.html', 'FinTrack - Your money. Your Google Sheet.', 'A private personal finance app that keeps every entry in a Google Sheet in your own Drive. Budgets, bills, goals, alerts and reports. No ads, no servers.', f'''
<section class="hero"><div class="container grid"><div>
<span class="eyebrow">Free personal finance app for Android</span><h1>Your money.<br><span>Your Google Sheet.</span></h1>
<p class="lead">FinTrack is a beautiful, simple way to track spending, plan bills and reach your goals. Everything is saved in a Google Sheet in your own Drive, so your data is always yours.</p>{GET}
<div class="strip"><span>{ic('check')} No ads</span><span>{ic('check')} No tracking</span><span>{ic('check')} Works offline</span><span>{ic('check')} Open your data anytime</span><span>{ic('check')} Open source</span></div></div>
{hero_phone()}</div></section>
<section class="alt" id="what-is-fintrack"><div class="container doc"><div class="center"><span class="eyebrow">About the app</span><h2>What is FinTrack?</h2></div>
<p><strong>FinTrack is a free, privacy-first personal finance app for Android</strong> that combines an expense tracker, budget planner, bill reminder and net worth tracker. Instead of sending your money data to a company server, FinTrack saves every transaction in a <strong>Google Sheet in your own Google Drive</strong>.</p>
<p>You can record income and expenses, set monthly budgets, plan recurring bills and loan EMIs, follow savings goals and investments such as DPS, FDR and Sanchayapatra, and read clear reports while keeping full ownership of your data. The app works offline, supports lakh and crore number grouping and includes a Simple mode for children and seniors. Its source code is open on GitHub.</p>
<p><a href="features.html">Explore all features</a> &middot; <a href="how-it-works.html">See how it works</a> &middot; <a href="open-source.html">View the open-source code</a></p></div></section>
<section><div class="container"><div class="center"><span class="eyebrow">Everything in one place</span><h2>Simple enough for beginners. Powerful enough for experts.</h2><p class="lead">From a child's first pocket money to a retiree's pension, FinTrack adapts to how you want to manage money.</p></div>
<div class="cards five">{''.join(card(f) for f in FEATURES)}</div><p class="center" style="margin-top:28px"><a class="btn ghost" href="features.html">Explore every feature</a></p></div></section>
<section id="who-is-it-for"><div class="container"><div class="center"><span class="eyebrow">Who it is for</span><h2>A budget and expense tracker for every kind of earner and saver</h2><p class="lead">Pick Simple, Standard or Advanced mode and use only what fits your life.</p></div>
<div class="cards three">{''.join(card(u) for u in USECASES)}</div></div></section>
<section class="alt"><div class="container split"><div><span class="eyebrow">Zero lock-in</span><h2>A normal spreadsheet you can open anywhere</h2><p class="lead">The Sheet FinTrack creates has a dashboard, budgets, charts and formulas that work on their own. The app is simply a faster, friendlier window onto it.</p>
<ul class="checks"><li>{ic('check')}<span>Edit in Google Sheets or in the app, they stay in sync.</span></li><li>{ic('check')}<span>Download as Excel or PDF whenever you like.</span></li><li>{ic('check')}<span>If a rule or number looks wrong, you can see exactly how it is calculated.</span></li></ul></div>
<div class="card reveal"><h3>What is inside your Sheet</h3><ul class="checks"><li>{ic('check')}<span>Transactions, accounts and balances</span></li><li>{ic('check')}<span>Budgets, summaries and a dashboard</span></li><li>{ic('check')}<span>Investments, loans and goals</span></li><li>{ic('check')}<span>Recurring bills and periodic costs</span></li><li>{ic('check')}<span>Settings, categories and rules</span></li></ul></div></div></section>
<section><div class="container"><div class="center"><span class="eyebrow">How it works</span><h2>Ready in about two minutes</h2></div>
<div class="steps"><div class="step"><div><h3>Sign in with Google</h3><p>FinTrack looks for your existing Sheet first, and only offers to create a new one if none exists.</p></div></div>
<div class="step"><div><h3>Set up what you have</h3><p>Enter your balances and your salary. A short wizard picks Simple, Standard or Advanced mode for you.</p></div></div>
<div class="step"><div><h3>Add as you go</h3><p>Tap the orange plus button, or paste a payment message. FinTrack sorts it into the right category.</p></div></div></div></div></section>
<section class="alt"><div class="container split"><div><span class="eyebrow">Privacy first</span><h2>We never see your money</h2><p class="lead">There is no FinTrack server. The app talks directly between your phone and your Google account. We cannot read, sell or share your data because we never receive it.</p>
<p><a class="btn ghost" href="security.html">How security works</a> &nbsp; <a href="privacy.html">Read the privacy policy</a></p></div>
<div class="card reveal">{badge('lock', '#34D399')}<h3>Built to be trusted</h3><p>Optional fingerprint or face lock, hidden amounts, and a one-tap option to wipe the app from your phone and revoke Google access.</p></div></div></section>
<section id="why-fintrack"><div class="container"><div class="center"><span class="eyebrow">Why FinTrack</span><h2>How FinTrack is different from a typical finance app</h2><p class="lead">A general comparison. Individual apps differ, so check what any app does with your data before you trust it.</p></div>
<div class="table-wrap"><table><thead><tr><th>What matters</th><th>Many finance apps</th><th>FinTrack</th></tr></thead><tbody>
<tr><td><strong>Where your data lives</strong></td><td>On the company's servers or cloud account</td><td>In a Google Sheet in your own Google Drive</td></tr>
<tr><td><strong>Ads and tracking</strong></td><td>Often ad-supported or analytics-driven</td><td>No ads and no tracking</td></tr>
<tr><td><strong>If you stop using the app</strong></td><td>Export options can be limited</td><td>Your data is already a normal spreadsheet</td></tr>
<tr><td><strong>Offline use</strong></td><td>Varies by app</td><td>Add and edit transactions offline, sync automatically</td></tr>
<tr><td><strong>Local money habits</strong></td><td>Often built around one country</td><td>Taka, lakh and crore, bKash, Nagad, DPS, FDR and a July to June fiscal year</td></tr>
<tr><td><strong>Source code</strong></td><td>Usually closed</td><td>Open on GitHub</td></tr></tbody></table></div></div></section>
<section class="alt" id="open-source"><div class="container split"><div><span class="eyebrow">Open source</span><h2>Open code you can read and trust</h2><p class="lead">The FinTrack app's source code is public on GitHub. Check how your data is handled, report issues or help improve it.</p>
<p><a class="btn" href="{REPO_APP}" rel="noopener">{ic('code')} View on GitHub</a> &nbsp; <a href="open-source.html">About our open-source approach</a></p></div>
<div class="card reveal">{badge('code', '#A78BFA')}<h3>Transparent by design</h3><p>A privacy promise is easier to believe when anyone can inspect the code behind it.</p></div></div></section>
<section><div class="container doc"><div class="center"><h2>Frequently asked questions</h2></div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ[:5])}<p class="center"><a href="faq.html">See all questions</a></p></div></section>
<section class="alt"><div class="container center"><h2>Take control of your money today</h2><p class="lead">Free, private and made to be easy.</p>{GET.replace('id="get"','')}</div></section>''')

pages['features.html'] = page('features.html', 'Features - FinTrack', 'Every FinTrack feature: tracking, budgets, bills, goals, investments, loans, alerts, reports, forecast, calendar, privacy and customisation.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Features</span><h1>Everything you need, nothing you do not</h1><p class="lead">Use only what you want. Simple mode hides the rest, and global search finds any feature in seconds.</p></div></div>
<section style="padding:28px 0 0"><div class="container"><nav class="toc" aria-label="On this page"><strong>Jump to:</strong> <a href="#track">Track</a> <a href="#plan">Plan</a> <a href="#grow">Grow</a> <a href="#understand">Understand</a> <a href="#stay-informed">Stay informed</a> <a href="#make-it-yours">Make it yours</a> <a href="#quick-facts">Quick facts</a></nav></div></section>
<section><div class="container"><div class="cards five">{''.join(card(f) for f in FEATURES)}</div></div></section>
{''.join(f'<section id="{e.lower().replace(" ", "-")}" class="{"alt" if i % 2 == 0 else ""}"><div class="container split"><div><span class="eyebrow">{e}</span><h2>{h}</h2><p class="lead">{p}</p></div><div class="card reveal"><ul class="checks">{"".join(f"<li>{ic(chr(99)+chr(104)+chr(101)+chr(99)+chr(107))}<span>{x}</span></li>" for x in items)}</ul></div></div></section>' for i, (e, h, p, items) in enumerate([
 ('Track', 'Every transaction, your way', 'Income, expenses, transfers between your accounts and investments, with as many entries per day as you like.', ['Quick entry: type "bkash 450 pathao" and it fills the form', 'Paste a bKash, Nagad, Rocket or bank message to prefill an entry', 'Automatic categories from keywords in your note', 'Search, filters, duplicate, edit and delete with undo', 'Cash, bank, bKash, Nagad and Rocket accounts with reconciliation']),
 ('Plan', 'Know what is coming before it arrives', 'Budgets, recurring bills, savings goals and an emergency fund, tied together in one monthly plan.', ['Monthly budget per category with warnings before you overspend', 'Income and salary overview: expected versus received, next payday', 'Periodic costs planner for yearly and quarterly bank charges and insurance', 'Regular costs like commute passes with one-tap logging', 'Money calendar for pay days, bills, EMIs and maturities']),
 ('Grow', 'Savings, investments and loans', 'Track what you own and what you owe.', ['DPS, FDR and Sanchayapatra with maturity dates and expected returns', 'Loan EMI, outstanding balance and next due date', 'Net worth: everything you own minus everything you owe', 'Savings goals showing the monthly amount each one needs', 'Calculators for EMI, deposits, DPS, goals and growth']),
 ('Understand', 'Reports that make sense', 'Clear charts and honest numbers, in monthly, quarterly, yearly or fiscal-year views.', ['Income versus expenses, savings rate and net savings', 'Category breakdown with drill-down to the transactions', 'Daily spending heatmap and weekday patterns', 'Safe-to-spend today and a 30, 60 or 90 day cash forecast', 'Financial health score, unusual spending and duplicate detection', 'Export your transactions as a CSV file']),
 ('Stay informed', 'Alerts that follow your rules', 'Create rules on your phone, like building a board. Nothing is sent to a server.', ['Balance goes below or above an amount, per account or in total', 'Budget reaches a percentage, or spending passes a limit', 'Bills, EMIs and maturities, a few days before they are due', 'Goal milestones, large expenses and "forgot to log" nudges', 'Daily reminders and a weekly summary']),
 ('Make it yours', 'Comfortable for every person', 'Simple, Standard and Advanced modes, large text, themes and icons for every category.', ['Dark, light, automatic and pure-black themes with accent colours', 'Text size up to extra large, simple mode with big buttons', 'Lakh and crore grouping, optional decimals, Bangla digits', 'Choose your own icon and colour for each category', 'Hide amounts with one tap, optional app lock'])]))}
<section id="quick-facts"><div class="container doc"><h2>FinTrack quick facts</h2><div class="table-wrap"><table><thead><tr><th>Fact</th><th>Details</th></tr></thead><tbody>
<tr><td><strong>Platform</strong></td><td>Android (Google Play listing coming soon)</td></tr>
<tr><td><strong>Price</strong></td><td>Free, with no subscriptions</td></tr>
<tr><td><strong>Ads and tracking</strong></td><td>None</td></tr>
<tr><td><strong>Where data is stored</strong></td><td>A Google Sheet in your own Google Drive</td></tr>
<tr><td><strong>Offline use</strong></td><td>Yes, for adding and editing transactions</td></tr>
<tr><td><strong>Modes</strong></td><td>Simple, Standard and Advanced</td></tr>
<tr><td><strong>Themes</strong></td><td>Dark, light, automatic and pure black</td></tr>
<tr><td><strong>Currency and numbers</strong></td><td>Taka by default, lakh and crore grouping, optional Bangla digits</td></tr>
<tr><td><strong>Privacy tools</strong></td><td>Optional fingerprint, face or PIN app lock and one-tap hide amounts</td></tr>
<tr><td><strong>Source code</strong></td><td>Open source on <a href="{REPO_APP}" rel="noopener">GitHub</a></td></tr></tbody></table></div></div></section>
<section class="alt"><div class="container center"><h2>See how it works</h2><p class="lead">From first sign-in to your first report.</p><p><a class="btn" href="how-it-works.html">How it works</a></p></div></section>''')

pages['how-it-works.html'] = page('how-it-works.html', 'How it works - FinTrack', 'How FinTrack uses your own Google Sheet as its only database, and what happens when you sign in, add entries and go offline.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">How it works</span><h1>Your phone talks straight to your Google Sheet</h1><p class="lead">No FinTrack server sits in the middle. That is why your data stays private.</p></div></div>
<section><div class="container"><div class="steps"><div class="step" id="step-1"><div><h3>1. Sign in with Google</h3><p>You approve access once. FinTrack first looks for a FinTrack Sheet you already have in your Drive, including after you are signed out. Only if none exists does it offer to create a fresh one from the template.</p></div></div>
<div class="step" id="step-2"><div><h3>2. Quick setup</h3><p>Choose Simple, Standard or Advanced mode, enter your balances and optionally your salary.</p></div></div>
<div class="step" id="step-3"><div><h3>3. Record your money</h3><p>Entries are saved on your phone instantly and written to the Sheet. Offline? They wait safely and sync later.</p></div></div>
<div class="step" id="step-4"><div><h3>4. See the whole picture</h3><p>Home, calendar, budgets, reports and alerts are all calculated on your phone from your Sheet.</p></div></div>
<div class="step" id="step-5"><div><h3>5. Open your Sheet anytime</h3><p>Everything is also visible in Google Sheets. Edit there if you like and the app picks it up. If both change the same entry, you choose which version to keep.</p></div></div></div></div></section>
<section><div class="container doc"><h2>Offline first, sync when you can</h2><p>Adding and editing transactions works without internet. Entries are saved on your phone first, then sent to your Sheet automatically as soon as you reconnect. Changes to other lists, such as accounts, need a connection.</p>
<h2>Why a Google Sheet instead of a server?</h2><p>A server would mean someone else holds your financial history. A Sheet in your own Drive keeps ownership with you, lets you inspect every formula and keeps your records usable even if you stop using the app.</p>
<h2>If the app and the Sheet disagree</h2><p>If you edit the same entry in Google Sheets and in the app, FinTrack shows both versions and lets you choose which one to keep.</p>
<p>Want to check the details yourself? The app is <a href="open-source.html">open source</a>, and the <a href="security.html">Security page</a> lists every Google permission and why it is needed.</p></div></section>
<section class="alt"><div class="container"><h2 class="center">The path your data takes</h2>
<svg viewBox="0 0 900 220" role="img" aria-label="Diagram: your phone talks directly to Google Drive. There is no FinTrack server." style="width:100%;margin-top:30px"><defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#FF7A2F"/></marker></defs>
<rect x="40" y="50" width="240" height="120" rx="20" fill="var(--surface)" stroke="var(--border)"/><text x="160" y="105" text-anchor="middle" fill="var(--text)" font-size="22" font-weight="700">Your phone</text><text x="160" y="135" text-anchor="middle" fill="var(--muted)" font-size="15">FinTrack app</text>
<rect x="620" y="50" width="240" height="120" rx="20" fill="var(--surface)" stroke="var(--border)"/><text x="740" y="105" text-anchor="middle" fill="var(--text)" font-size="22" font-weight="700">Your Google Drive</text><text x="740" y="135" text-anchor="middle" fill="var(--muted)" font-size="15">Your Sheet</text>
<line x1="290" y1="110" x2="608" y2="110" stroke="#FF7A2F" stroke-width="4" marker-end="url(#ar)"/><text x="450" y="92" text-anchor="middle" fill="var(--muted)" font-size="15">direct, encrypted connection</text>
<rect x="355" y="150" width="190" height="44" rx="12" fill="none" stroke="var(--border)" stroke-dasharray="6 6"/><text x="450" y="178" text-anchor="middle" fill="var(--muted)" font-size="14">No FinTrack server</text></svg></div></section>
<section><div class="container doc"><h2>What is in the Sheet</h2><p>FinTrack uses a ready-made template with these tabs:</p><ul><li><strong>Dashboard, Summary, Budget</strong> - calculated views of your money.</li><li><strong>Transactions</strong> - every entry you record.</li><li><strong>Accounts</strong> - balances and reconciliation.</li><li><strong>Investments, Loans, Goals</strong> - what you own, owe and plan.</li><li><strong>Recurring</strong> - bills, income and periodic costs.</li><li><strong>Settings</strong> - accounts, categories, payment methods and rules.</li></ul>
<div class="callout"><strong>Tip:</strong> Please edit entries in the app or in the normal cells of the Sheet. Cells with formulas are protected by convention so everything stays correct.</div></div></section>''')

PERM = [('See, edit, create and delete your Google Sheets spreadsheets', 'https://www.googleapis.com/auth/spreadsheets', 'To read your tracker Sheet and write new transactions, budgets and settings to it. This is how the app shows and updates your data.'),
        ('See, edit, create and delete only the specific Google Drive files you use with this app', 'https://www.googleapis.com/auth/drive.file', 'To create your tracker Sheet in your Drive and to find the Sheet FinTrack created before, so signing in again resumes the same Sheet. FinTrack cannot see your other Drive files.'),
        ('Email address, basic profile and OpenID', 'openid email profile', 'To show which Google account is connected and to remember which Sheet belongs to it on this phone.')]
pages['security.html'] = page('security.html', 'Security and privacy - FinTrack', 'How FinTrack protects your financial data: no servers, direct Google connection, minimal permissions, app lock and full control.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Security</span><h1>Designed so we never hold your data</h1><p class="lead">The safest data is the data we never receive.</p></div></div>
<section><div class="container"><div class="cards">
<div class="card reveal">{badge('shield','#34D399')}<h3>No FinTrack servers</h3><p>The app connects your phone directly to your Google account.</p></div>
<div class="card reveal">{badge('lock','#2F6BFF')}<h3>Secure sign-in</h3><p>Google sign-in tokens are kept in your phone's secure storage and can be revoked at any time.</p></div>
<div class="card reveal">{badge('users','#12B5A6')}<h3>You are in control</h3><p>Sign out, wipe the app, or delete the Sheet whenever you want.</p></div>
<div class="card reveal">{badge('bell','#FF7A2F')}<h3>On-device alerts</h3><p>Notification rules run on your phone. We cannot see them.</p></div></div></div></section>
<section class="alt"><div class="container"><h2>Why FinTrack asks for Google permissions</h2><p class="lead">We request the minimum needed and use it only to show and update your own Sheet.</p>
<table><thead><tr><th>Permission (as Google words it)</th><th>Why FinTrack needs it</th></tr></thead><tbody>{''.join(f'<tr><td><strong>{a}</strong><br><small style="color:var(--muted)">{b}</small></td><td>{c}</td></tr>' for a, b, c in PERM)}</tbody></table>
<div class="callout"><strong>Limited Use.</strong> FinTrack's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy#additional_requirements_for_specific_api_scopes">Google API Services User Data Policy</a>, including the Limited Use requirements. We do not use Google user data for advertising, we do not sell it, and no human reads it.</div></div></section>
<section><div class="container doc"><h2>Open-source transparency</h2><p>The FinTrack app's source code is public on <a href="{REPO_APP}" rel="noopener">GitHub</a>. That lets technically minded users check how the app talks to Google and what it stores on the phone. Read more on the <a href="open-source.html">Open source page</a>.</p>
<h2>On your phone</h2><ul><li>Optional app lock with fingerprint, face or device PIN.</li><li>An optional privacy screen hides the app in your recent-apps list and blocks screenshots.</li><li>One-tap "hide amounts" masks balances everywhere.</li><li>A temporary copy of your data may be kept in the app's private storage so it works offline. It is removed by "Delete data on this phone".</li></ul>
<h2>Revoking access</h2><p>You can remove FinTrack's access at any time at <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>. See <a href="delete-data.html">Delete your data</a> for all options.</p>
<h2>Reporting a security issue</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the subject "Security". Please give us reasonable time to respond before sharing details publicly.</p></div></section>''')

pages['faq.html'] = page('faq.html', 'FAQ - FinTrack', 'Answers to common questions about FinTrack: data storage, offline use, permissions, children and seniors, notifications and deleting data.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">FAQ</span><h1>Frequently asked questions</h1></div></div><section><div class="container doc">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}<p>Still need help? <a href="support.html">Contact support</a>.</p></div></section>''')

pages['support.html'] = page('support.html', 'Support - FinTrack', 'Get help with FinTrack: contact us, fix common problems and learn how to report a bug.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Support</span><h1>We are happy to help</h1><p class="lead">Write to us and describe what you expected to happen. Please never send passwords, PINs or OTPs.</p><p><a class="btn" href="mailto:{EMAIL}">{ic('mail')} {EMAIL}</a></p></div></div>
<section><div class="container doc"><h2>Quick fixes</h2><h3>I was signed out</h3><p>Open the app and tap Continue with Google using the same account. Your existing Sheet is found automatically.</p>
<h3>Numbers do not match my Sheet</h3><p>Pull down on the Home screen to refresh. Then open More, Sheet Doctor to check for edited headers or full lists.</p>
<h3>The sign-in screen says the app is not verified</h3><p>Tap Advanced, then continue. This message appears for apps that Google has not finished reviewing yet.</p>
<h3>I do not get notifications</h3><p>Open More, Alerts and reminders and switch notifications on. Then allow notifications for FinTrack in your phone settings and make sure battery saver is not stopping the app.</p>
<h2>Report a bug or suggest a feature</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or open an issue on <a href="{REPO_APP}/issues" rel="noopener">GitHub</a>. Please do not post personal or financial details publicly.</p>
<h2>When you write to us, include</h2><ul><li>Your phone model and Android version.</li><li>The app version (More, About).</li><li>What you did, what you expected and what happened instead.</li><li>A screenshot with amounts hidden, if possible.</li></ul></div></section>''')

pages['about.html'] = page('about.html', 'About - FinTrack', 'About FinTrack: why we built a finance app that keeps your data in your own Google Sheet.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">About</span><h1>Money tools should respect you</h1></div></div>
<section><div class="container doc"><p>Most finance apps ask you to hand over your data and hope for the best. FinTrack takes a different path: your data stays in a Google Sheet you own, and the app is just a friendlier way to use it.</p>
<h2>Our principles</h2><ul><li><strong>Your data is yours.</strong> Stored in your Drive, open any time, exportable always.</li><li><strong>Private by design.</strong> No servers, no ads, no tracking.</li><li><strong>Easy for everyone.</strong> From children to seniors, beginners to experts.</li><li><strong>Honest numbers.</strong> Clear formulas you can inspect in the Sheet.</li></ul>
<h2>Built for real life</h2><p>FinTrack understands taka, lakh and crore, bKash and Nagad, DPS and FDR, yearly bank charges and the July to June fiscal year, while working for anyone who wants a calm way to track money.</p>
<h2>Open source</h2><p>The FinTrack app is open source. You can read the code, report issues and suggest improvements on <a href="{REPO_APP}" rel="noopener">GitHub</a>. Learn more on the <a href="open-source.html">Open source page</a>.</p>
<h2>Who we are</h2><p>FinTrack is designed and developed by <a href="{DEV_URL}" rel="author me noopener" target="_blank">{NAME}</a> and published under the FinTrack name. Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>''')

pages['privacy.html'] = page('privacy.html', 'Privacy policy - FinTrack', 'FinTrack privacy policy: we do not collect your data. Your financial data stays in your own Google Sheet. Google API Limited Use disclosure.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Legal</span><h1>Privacy policy</h1><p class="lead">Last updated: {UPDATED}</p></div></div>
<section><div class="container doc">
<div class="callout"><strong>In short:</strong> FinTrack does not collect, store, sell or share your personal or financial data. Your data lives in a Google Sheet in your own Google Drive.</div>
<h2>1. Who we are</h2><p>FinTrack ("the app", "we") is published by {NAME}. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Information we collect</h2><p>We do not operate servers that receive your data. We do not collect personal information, analytics, advertising identifiers, location, contacts, photos or SMS messages. We have no user accounts of our own.</p>
<h2>3. Google user data</h2><p><strong>What we access.</strong> When you sign in with Google, FinTrack requests these permissions: (a) view and edit your Google Sheets spreadsheets, (b) view and edit only the Drive files created or opened with FinTrack, and (c) your email address and basic profile.</p>
<p><strong>How we use it.</strong> We use this access only to create your FinTrack Sheet, find it again when you sign in, and read and write the entries you make. The email address is shown inside the app and used on your phone to remember which Sheet belongs to which account.</p>
<p><strong>Where it goes.</strong> Data flows directly between your phone and Google. It is not sent to any server operated by us or by any third party. Sign-in tokens are stored in your phone's secure storage. A temporary copy of your Sheet data may be kept in the app's private storage on your phone so the app works offline.</p>
<p><strong>Sharing and transfer.</strong> We do not sell, rent, share or transfer Google user data to anyone. We do not use it for advertising, profiling or to train AI or machine learning models, and no human reads it.</p>
<p><strong>Limited Use.</strong> FinTrack's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy#additional_requirements_for_specific_api_scopes">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<p><strong>Retention and deletion.</strong> We hold no copy of your data. The Sheet stays in your Drive until you delete it. Local data on your phone is removed by choosing Settings, then "Delete data on this phone and sign out", or by uninstalling the app. See <a href="delete-data.html">Delete your data</a>.</p>
<h2>4. Permissions on your device</h2><ul><li><strong>Internet</strong> to reach Google.</li><li><strong>Notifications</strong> (optional) for alerts you create. They are scheduled and shown on your phone.</li><li><strong>Biometrics</strong> (optional) for app lock. We never receive biometric data; it stays with your device.</li><li><strong>Vibration and background tasks</strong> for haptics and for checking your alert rules.</li></ul>
<h2>5. Children</h2><p>FinTrack does not knowingly collect information from anyone, including children. Because the app uses a Google account, children should use it with a parent or guardian who manages that account.</p>
<h2>6. Security</h2><p>We reduce risk by not having servers or databases of your data. The app uses encrypted connections to Google, stores tokens in secure storage and offers an optional app lock. No system is perfectly secure; you are also responsible for protecting your Google account and phone.</p>
<h2>7. Your rights</h2><p>Because we hold no personal data about you, there is nothing for us to access, correct or delete. You control your data directly in your Google account and Sheet, and can revoke access at <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>. If you are in the EEA, UK or another region with data protection laws, these rights apply to your data in Google's services under Google's own terms and privacy policy.</p>
<h2>8. International use</h2><p>Your data is stored where Google stores your Drive. We do not transfer it ourselves.</p>
<h2>9. Changes</h2><p>If we change this policy, we will update the date above and, for material changes, tell you in the app.</p>
<h2>10. Contact</h2><p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>''')

pages['terms.html'] = page('terms.html', 'Terms of service - FinTrack', 'FinTrack terms of service.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Legal</span><h1>Terms of service</h1><p class="lead">Last updated: {UPDATED}</p></div></div>
<section><div class="container doc">
<h2>1. Agreement</h2><p>By using FinTrack you agree to these terms. If you do not agree, please do not use the app.</p>
<h2>2. What FinTrack is</h2><p>FinTrack is a personal finance tracking and planning app that stores its data in a Google Sheet in your own Google Drive. You need a Google account to use it.</p>
<h2>3. Your account and data</h2><p>You are responsible for your Google account, your phone and the content of your Sheet. You own your data. We do not receive or store it.</p>
<h2>4. Acceptable use</h2><p>Do not misuse the app, attempt to disrupt it, or use it in a way that breaks the law or Google's terms.</p>
<h2>5. Not financial advice</h2><p>FinTrack provides tools and general education only. It is not financial, tax, investment or legal advice. Calculations, forecasts, interest and tax figures are estimates. Your bank or institution statements are authoritative.</p>
<h2>6. Availability and changes</h2><p>We may change, suspend or discontinue features at any time. The app depends on Google services that we do not control.</p>
<h2>7. No warranty</h2><p>FinTrack is provided "as is" and "as available" without warranties of any kind, to the extent permitted by law.</p>
<h2>8. Limitation of liability</h2><p>To the extent permitted by law, we are not liable for indirect or consequential loss, or for loss of data or profit arising from use of the app. Keep your own backups; your Sheet can be downloaded from Google Drive at any time.</p>
<h2>9. Ending use</h2><p>You can stop using FinTrack at any time. See <a href="delete-data.html">Delete your data</a>.</p>
<h2>10. Changes to these terms</h2><p>We may update these terms. Continued use after an update means you accept the new terms.</p>
<h2>11. Governing law</h2><p>These terms are governed by the laws of {COUNTRY}. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>''')

pages['delete-data.html'] = page('delete-data.html', 'Delete your data - FinTrack', 'How to delete your FinTrack data: wipe the app, revoke Google access and delete your Sheet.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Your data</span><h1>Delete your data</h1><p class="lead">You are always in control. FinTrack holds no copy of your data on any server, so there is nothing to delete on our side.</p></div></div>
<section><div class="container doc"><h2>Option 1: remove data from your phone</h2><p>In the app open <strong>Settings</strong> and choose <strong>Delete data on this phone and sign out</strong>. This removes saved options, the offline copy, alerts and sign-in from the phone and revokes FinTrack's access to your Google account.</p>
<h2>Option 2: revoke Google access</h2><p>Go to <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>, choose FinTrack and select <strong>Delete all connections</strong>.</p>
<h2>Option 3: delete your Sheet</h2><p>Your finance data is in a Google Sheet named like "Finance Tracker Pro" in your Google Drive. Move it to Bin and then empty the Bin to remove it permanently. Download a copy first if you want to keep a record.</p>
<h2>Option 4: uninstall the app</h2><p>Uninstalling removes all app data from your phone.</p>
<div class="callout">Need help? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</div></div></section>''')

pages['open-source.html'] = page('open-source.html', '', '', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Open source</span><h1>Open-source personal finance app</h1><p class="lead">The FinTrack app's source code is public on GitHub. Read it, check how your data is handled, report issues and help make it better.</p>
<div class="cta-row"><a class="btn" href="{REPO_APP}" rel="noopener">{ic('code')} View FinTrack on GitHub</a><a class="btn ghost" href="{REPO_APP}/issues" rel="noopener">Report an issue</a></div></div></div>
<section><div class="container"><div class="cards">
<div class="card reveal">{badge('code', '#A78BFA')}<h3>Transparent by design</h3><p>You do not have to take our word for it. The code behind the app is there for anyone to read.</p></div>
<div class="card reveal">{badge('shield', '#34D399')}<h3>Check the privacy promise</h3><p>FinTrack says it has no server of its own and talks directly to Google. With public code, technical users can inspect that for themselves.</p></div>
<div class="card reveal">{badge('bulb', '#F5A524')}<h3>Learn from real code</h3><p>Students and developers can study how a real personal finance app works with Google Sheets and offline sync.</p></div>
<div class="card reveal">{badge('users', '#12B5A6')}<h3>Shaped by its users</h3><p>Bug reports, ideas and pull requests help FinTrack get better for everyone.</p></div></div></div></section>
<section class="alt"><div class="container split"><div><span class="eyebrow">Get the code</span><h2>Clone the repository</h2><p class="lead">The repository README explains the project. Use the command on the right to download a copy.</p></div>
<div class="card reveal"><pre><code>git clone {REPO_APP}.git</code></pre></div></div></section>
<section><div class="container doc"><h2>Why FinTrack is open source</h2><p>A finance app asks for trust. FinTrack keeps your records in a Google Sheet in your own Drive and has no server that receives your data. Publishing the app's source code lets anyone confirm how it behaves instead of relying on a promise.</p>
<h2>How to contribute</h2><ul><li><strong>Report a bug.</strong> Open an issue on <a href="{REPO_APP}/issues" rel="noopener">GitHub</a> with your phone model, Android version and the steps to reproduce it.</li><li><strong>Suggest a feature.</strong> Describe the problem you want solved and how you would use the feature.</li><li><strong>Send a pull request.</strong> Read the repository README first, then open a pull request with a clear description.</li><li><strong>Share the project.</strong> Star the repository and tell someone who wants a private way to track money.</li></ul>
<h2>License</h2><p>Check the <a href="{REPO_APP}" rel="noopener">repository</a> for the license and usage terms of the source code.</p>
<h2>Maintainer</h2><p>FinTrack is designed and developed by <a href="{DEV_URL}" rel="author me noopener" target="_blank">{NAME}</a>. Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<div class="callout"><strong>Never share secrets.</strong> Do not post passwords, PINs, OTPs, access tokens or real financial details in public issues.</div></div></section>''')

_pop = ''.join(f'<a class="card rel" href="{path(f)}"><h3>{META[f]["name"]}</h3><p>{META[f]["short"]}</p></a>' for f in ['features.html', 'how-it-works.html', 'security.html', 'faq.html', 'open-source.html', 'support.html'])
pages['404.html'] = page('404.html', '', '', f'''<section><div class="container center"><span class="eyebrow">Error 404</span><h1>Page not found</h1><p class="lead">Sorry, that page does not exist or may have moved. Try one of the pages below.</p><div class="cta-row" style="justify-content:center"><a class="btn" href="index.html">Back to home</a><a class="btn ghost" href="support.html">Contact support</a></div></div></section>
<section class="alt"><div class="container"><h2 class="center">Popular pages</h2><div class="cards">{_pop}</div></div></section>''')

for fn, content in pages.items():
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(content)

# ---------------------------------------------------------------- sitemap
ORDER = [('index.html', '1.0', 'weekly'), ('features.html', '0.9', 'monthly'), ('how-it-works.html', '0.8', 'monthly'), ('security.html', '0.8', 'monthly'),
         ('open-source.html', '0.8', 'monthly'), ('faq.html', '0.8', 'monthly'), ('about.html', '0.6', 'yearly'), ('support.html', '0.6', 'monthly'),
         ('privacy.html', '0.4', 'yearly'), ('terms.html', '0.4', 'yearly'), ('delete-data.html', '0.4', 'yearly')]
def sm(f, p, ch):
    img = f'<image:image><image:loc>{OG}</image:loc><image:title>FinTrack personal finance app</image:title><image:caption>{html.escape(OG_ALT)}</image:caption></image:image>' if f == 'index.html' else ''
    return f'<url><loc>{url(f)}</loc><lastmod>{LASTMOD}</lastmod><changefreq>{ch}</changefreq><priority>{p}</priority><xhtml:link rel="alternate" hreflang="en" href="{url(f)}"/>{img}</url>'
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + '\n'.join(sm(*o) for o in ORDER) + '\n</urlset>\n')

# ---------------------------------------------------------------- robots / crawl files
AI_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'Bingbot', 'DuckDuckBot', 'YandexBot', 'Baiduspider']
open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write(
    f'# FinTrack robots.txt - {DOMAIN}/\n# Everything public is crawlable. Remove a bot block below to change its access.\n\nUser-agent: *\nAllow: /\n\n'
    + ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in AI_BOTS) + f'Sitemap: {DOMAIN}/sitemap.xml\n')

open(os.path.join(OUT, 'site.webmanifest'), 'w', encoding='utf-8').write(json.dumps({
    'id': '/', 'name': 'FinTrack - Personal Finance & Expense Tracker', 'short_name': 'FinTrack',
    'description': 'Free, private expense tracker and budget planner that saves your data in your own Google Sheet.',
    'lang': 'en', 'dir': 'ltr', 'start_url': '/', 'scope': '/', 'display': 'standalone', 'orientation': 'portrait-primary',
    'theme_color': '#070B14', 'background_color': '#070B14', 'categories': ['finance', 'productivity', 'utilities'],
    'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
              {'src': '/assets/logo-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
              {'src': '/assets/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
    'shortcuts': [{'name': 'Features', 'url': '/features'}, {'name': 'FAQ', 'url': '/faq'}, {'name': 'Support', 'url': '/support'}]}, indent=2) + '\n')

open(os.path.join(OUT, 'browserconfig.xml'), 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="utf-8"?>\n<browserconfig><msapplication><tile><square150x150logo src="/assets/mstile-150.png"/><TileColor>#070B14</TileColor></tile></msapplication></browserconfig>\n')
open(os.path.join(OUT, 'BingSiteAuth.xml'), 'w', encoding='utf-8').write(
    f'<?xml version="1.0"?>\n<users>\n\t<user>REPLACE_WITH_BING_XML_AUTH_CODE</user>\n</users>\n')

open(os.path.join(OUT, 'humans.txt'), 'w', encoding='utf-8').write(
    f'/* TEAM */\nDeveloper: {NAME}\nSite: {DEV_URL}\nContact: {EMAIL}\nLocation: {COUNTRY}\n\n/* SITE */\nName: {SITE_NAME}\nURL: {DOMAIN}/\nLast update: {LASTMOD}\nStandards: HTML5, CSS3, JSON-LD, WCAG 2.1 AA (target)\nComponents: Plain HTML, CSS and JavaScript. Hosted on Cloudflare Pages.\nSource: {REPO_APP}\n')

os.makedirs(os.path.join(OUT, '.well-known'), exist_ok=True)
open(os.path.join(OUT, '.well-known', 'security.txt'), 'w', encoding='utf-8').write(
    f'Contact: mailto:{EMAIL}\nExpires: 2027-12-01T00:00:00.000Z\nPreferred-Languages: en\nCanonical: {DOMAIN}/.well-known/security.txt\nPolicy: {url("security.html")}\n')

_sections = [('Core pages', ['index.html', 'features.html', 'how-it-works.html', 'security.html', 'open-source.html', 'faq.html']), ('Support and legal', ['support.html', 'about.html', 'privacy.html', 'terms.html', 'delete-data.html'])]
_llm = (f'# {SITE_NAME}\n\n> FinTrack is a free, privacy-first personal finance app for Android. It works as an expense tracker, budget planner, bill reminder and net worth tracker, and saves all data in a Google Sheet in the user\'s own Google Drive. No ads, no tracking, no FinTrack servers, works offline. The app source code is open on GitHub.\n\n'
        f'Status: Google Play listing coming soon. Developer: {NAME} ({DEV_URL}). Contact: {EMAIL}. Source code: {REPO_APP}\n\n')
for title, fl in _sections:
    _llm += f'## {title}\n' + ''.join(f'- [{META[f]["name"]}]({url(f)}): {META[f]["desc"]}\n' for f in fl) + '\n'
_llm += '## Key facts\n- Platform: Android\n- Price: free, no subscriptions, no ads\n- Data storage: a Google Sheet in the user\'s own Google Drive (no FinTrack server)\n- Works offline for adding and editing transactions\n- Built for taka, lakh and crore, bKash, Nagad, Rocket, DPS, FDR and Sanchayapatra, and works for anyone\n- Not financial advice\n'
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf-8').write(_llm)

open(os.path.join(OUT, '_headers'), 'w', encoding='utf-8').write('''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  Cross-Origin-Opener-Policy: same-origin
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests

/assets/*
  Cache-Control: public, max-age=2592000

/css/*
  Cache-Control: public, max-age=86400

/js/*
  Cache-Control: public, max-age=86400

/favicon.ico
  Cache-Control: public, max-age=2592000

/site.webmanifest
  Content-Type: application/manifest+json; charset=utf-8

/llms.txt
  Content-Type: text/plain; charset=utf-8

# Keep Cloudflare preview deployments (<hash>.getfintrack.pages.dev) out of search results
https://:version.getfintrack.pages.dev/*
  X-Robots-Tag: noindex
''')
open(os.path.join(OUT, '_redirects'), 'w', encoding='utf-8').write(f'''# Friendly aliases -> canonical clean URLs
/privacy-policy /privacy 301
/terms-of-service /terms 301
/terms-and-conditions /terms 301
/contact /support 301
/help /support 301
/delete /delete-data 301
/delete-account /delete-data 301
/data-deletion /delete-data 301
/source /open-source 301
/opensource /open-source 301
/github {REPO_APP} 302
/sitemap /sitemap.xml 301
''')
print('built', len(pages), 'pages')
