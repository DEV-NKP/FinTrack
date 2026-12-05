"""Builds the static FinTrack website (multi-page HTML/CSS/JS). Run: python tools/build_site.py
Then replace placeholders with your real details: python tools/set_site.py --domain example.com --email you@example.com --name "Your Name"."""
import os, html, datetime
OUT = os.path.join(os.path.dirname(__file__), '..')
DOMAIN, EMAIL, NAME = 'https://YOUR-DOMAIN.com', 'support@YOUR-DOMAIN.com', '[Publisher name]'
UPDATED = 'December 2026'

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
 'sliders': '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
}
def ic(n, cls='icon'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[n]}</svg>'
def badge(n, color='#2F6BFF'): return f'<div class="badge" style="--c:{color}">{ic(n)}</div>'

NAV = [('index.html', 'Home'), ('features.html', 'Features'), ('how-it-works.html', 'How it works'), ('security.html', 'Security'), ('faq.html', 'FAQ'), ('support.html', 'Support')]
def page(fname, title, desc, body, head_extra='', current=None):
    nav = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == (current or fname) else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}/{'' if fname == 'index.html' else fname}">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{DOMAIN}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#070B14">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="css/style.css"><script src="js/main.js"></script>{head_extra}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="container nav">
<a class="brand" href="index.html" aria-label="FinTrack home"><img src="assets/logo-icon.svg" alt="" width="38" height="38">FinTrack</a>
<nav aria-label="Main"><ul id="nav-list">{nav}</ul></nav>
<div class="nav-actions"><button class="icon-btn" id="theme-toggle" aria-label="Switch between dark and light theme" aria-pressed="false">{ic('moon')}</button>
<a class="btn" href="index.html#get">Get the app</a><button class="icon-btn menu-btn" id="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav-list">{ic('menu')}</button></div>
</div></header>
<main id="main">{body}</main>
<footer class="site"><div class="container"><div class="fgrid">
<div><a class="brand" href="index.html"><img src="assets/logo-icon.svg" alt="" width="38" height="38">FinTrack</a><p style="color:var(--muted);max-width:34ch">Your money. Your Google Sheet. A private personal finance app for everyone.</p></div>
<div><h4>Product</h4><ul><li><a href="features.html">Features</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="security.html">Security</a></li><li><a href="faq.html">FAQ</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="about.html">About</a></li><li><a href="support.html">Support</a></li><li><a href="mailto:{EMAIL}">Contact</a></li></ul></div>
<div><h4>Legal</h4><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms of service</a></li><li><a href="delete-data.html">Delete your data</a></li></ul></div>
</div><div class="legal"><p>&copy; <span id="year">2026</span> FinTrack. All rights reserved.</p>
<p>FinTrack's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy#additional_requirements_for_specific_api_scopes">Google API Services User Data Policy</a>, including the Limited Use requirements. FinTrack is not affiliated with or endorsed by Google. Google Sheets, Google Drive and Google Play are trademarks of Google LLC.</p></div></div></footer>
</body></html>'''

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
 ('Is this financial advice?', 'No. FinTrack is a tracking and planning tool. Interest and tax figures are estimates and your bank statement is the final word.'),
]

pages = {}
GET = f'''<div class="cta-row" id="get"><a class="btn accent big" href="#get" aria-disabled="true">{ic('play')} Google Play (coming soon)</a><a class="btn ghost big" href="features.html">See all features</a></div>
<p class="note">Android. Free. No ads. Sign in with Google to create or reconnect your own Sheet.</p>'''
pages['index.html'] = page('index.html', 'FinTrack - Your money. Your Google Sheet.', 'A private personal finance app that keeps every entry in a Google Sheet in your own Drive. Budgets, bills, goals, alerts and reports. No ads, no servers.', f'''
<section class="hero"><div class="container grid"><div>
<span class="eyebrow">Personal finance app</span><h1>Your money.<br><span>Your Google Sheet.</span></h1>
<p class="lead">FinTrack is a beautiful, simple way to track spending, plan bills and reach your goals. Everything is saved in a Google Sheet in your own Drive, so your data is always yours.</p>{GET}
<div class="strip"><span>{ic('check')} No ads</span><span>{ic('check')} No tracking</span><span>{ic('check')} Works offline</span><span>{ic('check')} Open your data anytime</span></div></div>
{hero_phone()}</div></section>
<section><div class="container"><div class="center"><span class="eyebrow">Everything in one place</span><h2>Simple enough for beginners. Powerful enough for experts.</h2><p class="lead">From a child's first pocket money to a retiree's pension, FinTrack adapts to how you want to manage money.</p></div>
<div class="cards">{''.join(card(f) for f in FEATURES)}</div><p class="center" style="margin-top:28px"><a class="btn ghost" href="features.html">Explore every feature</a></p></div></section>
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
<section><div class="container doc"><div class="center"><h2>Questions</h2></div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ[:5])}<p class="center"><a href="faq.html">See all questions</a></p></div></section>
<section class="alt"><div class="container center"><h2>Take control of your money today</h2><p class="lead">Free, private and made to be easy.</p>{GET.replace('id="get"','')}</div></section>''',
 head_extra=f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MobileApplication","name":"FinTrack","operatingSystem":"Android","applicationCategory":"FinanceApplication","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"description":"Personal finance app that stores your data in your own Google Sheet.","url":"{DOMAIN}"}}</script>')

pages['features.html'] = page('features.html', 'Features - FinTrack', 'Every FinTrack feature: tracking, budgets, bills, goals, investments, loans, alerts, reports, forecast, calendar, privacy and customisation.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Features</span><h1>Everything you need, nothing you do not</h1><p class="lead">Use only what you want. Simple mode hides the rest, and global search finds any feature in seconds.</p></div></div>
<section><div class="container"><div class="cards">{''.join(card(f) for f in FEATURES)}</div></div></section>
{''.join(f'<section class="{"alt" if i % 2 == 0 else ""}"><div class="container split"><div><span class="eyebrow">{e}</span><h2>{h}</h2><p class="lead">{p}</p></div><div class="card reveal"><ul class="checks">{"".join(f"<li>{ic(chr(99)+chr(104)+chr(101)+chr(99)+chr(107))}<span>{x}</span></li>" for x in items)}</ul></div></div></section>' for i, (e, h, p, items) in enumerate([
 ('Track', 'Every transaction, your way', 'Income, expenses, transfers between your accounts and investments, with as many entries per day as you like.', ['Quick entry: type "bkash 450 pathao" and it fills the form', 'Paste a bKash, Nagad, Rocket or bank message to prefill an entry', 'Automatic categories from keywords in your note', 'Search, filters, duplicate, edit and delete with undo', 'Cash, bank, bKash, Nagad and Rocket accounts with reconciliation']),
 ('Plan', 'Know what is coming before it arrives', 'Budgets, recurring bills, savings goals and an emergency fund, tied together in one monthly plan.', ['Monthly budget per category with warnings before you overspend', 'Income and salary overview: expected versus received, next payday', 'Periodic costs planner for yearly and quarterly bank charges and insurance', 'Regular costs like commute passes with one-tap logging', 'Money calendar for pay days, bills, EMIs and maturities']),
 ('Grow', 'Savings, investments and loans', 'Track what you own and what you owe.', ['DPS, FDR and Sanchayapatra with maturity dates and expected returns', 'Loan EMI, outstanding balance and next due date', 'Net worth: everything you own minus everything you owe', 'Savings goals showing the monthly amount each one needs', 'Calculators for EMI, deposits, DPS, goals and growth']),
 ('Understand', 'Reports that make sense', 'Clear charts and honest numbers, in monthly, quarterly, yearly or fiscal-year views.', ['Income versus expenses, savings rate and net savings', 'Category breakdown with drill-down to the transactions', 'Daily spending heatmap and weekday patterns', 'Safe-to-spend today and a 30, 60 or 90 day cash forecast', 'Financial health score, unusual spending and duplicate detection', 'Export your transactions as a CSV file']),
 ('Stay informed', 'Alerts that follow your rules', 'Create rules on your phone, like building a board. Nothing is sent to a server.', ['Balance goes below or above an amount, per account or in total', 'Budget reaches a percentage, or spending passes a limit', 'Bills, EMIs and maturities, a few days before they are due', 'Goal milestones, large expenses and "forgot to log" nudges', 'Daily reminders and a weekly summary']),
 ('Make it yours', 'Comfortable for every person', 'Simple, Standard and Advanced modes, large text, themes and icons for every category.', ['Dark, light, automatic and pure-black themes with accent colours', 'Text size up to extra large, simple mode with big buttons', 'Lakh and crore grouping, optional decimals, Bangla digits', 'Choose your own icon and colour for each category', 'Hide amounts with one tap, optional app lock'])]))}
<section class="alt"><div class="container center"><h2>See how it works</h2><p class="lead">From first sign-in to your first report.</p><p><a class="btn" href="how-it-works.html">How it works</a></p></div></section>''')

pages['how-it-works.html'] = page('how-it-works.html', 'How it works - FinTrack', 'How FinTrack uses your own Google Sheet as its only database, and what happens when you sign in, add entries and go offline.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">How it works</span><h1>Your phone talks straight to your Google Sheet</h1><p class="lead">No FinTrack server sits in the middle. That is why your data stays private.</p></div></div>
<section><div class="container"><div class="steps"><div class="step"><div><h3>1. Sign in with Google</h3><p>You approve access once. FinTrack first looks for a FinTrack Sheet you already have in your Drive, including after you are signed out. Only if none exists does it offer to create a fresh one from the template.</p></div></div>
<div class="step"><div><h3>2. Quick setup</h3><p>Choose Simple, Standard or Advanced mode, enter your balances and optionally your salary.</p></div></div>
<div class="step"><div><h3>3. Record your money</h3><p>Entries are saved on your phone instantly and written to the Sheet. Offline? They wait safely and sync later.</p></div></div>
<div class="step"><div><h3>4. See the whole picture</h3><p>Home, calendar, budgets, reports and alerts are all calculated on your phone from your Sheet.</p></div></div>
<div class="step"><div><h3>5. Open your Sheet anytime</h3><p>Everything is also visible in Google Sheets. Edit there if you like and the app picks it up. If both change the same entry, you choose which version to keep.</p></div></div></div></div></section>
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
<section><div class="container doc"><h2>On your phone</h2><ul><li>Optional app lock with fingerprint, face or device PIN.</li><li>An optional privacy screen hides the app in your recent-apps list and blocks screenshots.</li><li>One-tap "hide amounts" masks balances everywhere.</li><li>A temporary copy of your data may be kept in the app's private storage so it works offline. It is removed by "Delete data on this phone".</li></ul>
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
<h2>When you write to us, include</h2><ul><li>Your phone model and Android version.</li><li>The app version (More, About).</li><li>What you did, what you expected and what happened instead.</li><li>A screenshot with amounts hidden, if possible.</li></ul></div></section>''')

pages['about.html'] = page('about.html', 'About - FinTrack', 'About FinTrack: why we built a finance app that keeps your data in your own Google Sheet.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">About</span><h1>Money tools should respect you</h1></div></div>
<section><div class="container doc"><p>Most finance apps ask you to hand over your data and hope for the best. FinTrack takes a different path: your data stays in a Google Sheet you own, and the app is just a friendlier way to use it.</p>
<h2>Our principles</h2><ul><li><strong>Your data is yours.</strong> Stored in your Drive, open any time, exportable always.</li><li><strong>Private by design.</strong> No servers, no ads, no tracking.</li><li><strong>Easy for everyone.</strong> From children to seniors, beginners to experts.</li><li><strong>Honest numbers.</strong> Clear formulas you can inspect in the Sheet.</li></ul>
<h2>Built for real life</h2><p>FinTrack understands taka, lakh and crore, bKash and Nagad, DPS and FDR, yearly bank charges and the July to June fiscal year, while working for anyone who wants a calm way to track money.</p>
<h2>Who we are</h2><p>FinTrack is published by {NAME}. Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>''')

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
<h2>11. Governing law</h2><p>These terms are governed by the laws of [Your country or state]. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>''')

pages['delete-data.html'] = page('delete-data.html', 'Delete your data - FinTrack', 'How to delete your FinTrack data: wipe the app, revoke Google access and delete your Sheet.', f'''
<div class="page-head"><div class="container"><span class="eyebrow">Your data</span><h1>Delete your data</h1><p class="lead">You are always in control. FinTrack holds no copy of your data on any server, so there is nothing to delete on our side.</p></div></div>
<section><div class="container doc"><h2>Option 1: remove data from your phone</h2><p>In the app open <strong>Settings</strong> and choose <strong>Delete data on this phone and sign out</strong>. This removes saved options, the offline copy, alerts and sign-in from the phone and revokes FinTrack's access to your Google account.</p>
<h2>Option 2: revoke Google access</h2><p>Go to <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>, choose FinTrack and select <strong>Delete all connections</strong>.</p>
<h2>Option 3: delete your Sheet</h2><p>Your finance data is in a Google Sheet named like "Finance Tracker Pro" in your Google Drive. Move it to Bin and then empty the Bin to remove it permanently. Download a copy first if you want to keep a record.</p>
<h2>Option 4: uninstall the app</h2><p>Uninstalling removes all app data from your phone.</p>
<div class="callout">Need help? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</div></div></section>''')

pages['404.html'] = page('404.html', 'Page not found - FinTrack', 'Page not found.', f'<section><div class="container center"><h1>Page not found</h1><p class="lead">That page does not exist.</p><p><a class="btn" href="index.html">Back to home</a></p></div></section>')

for fn, content in pages.items():
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(content)
urls = ''.join(f'<url><loc>{DOMAIN}/{"" if f == "index.html" else f}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>' for f in pages if f != '404.html')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
open(os.path.join(OUT, 'site.webmanifest'), 'w').write('{"name":"FinTrack","short_name":"FinTrack","theme_color":"#070B14","background_color":"#070B14","display":"standalone","icons":[{"src":"assets/logo-512.png","sizes":"512x512","type":"image/png"}]}')
print('built', len(pages), 'pages')
