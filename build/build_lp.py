import json, re
helmet = open('/home/claude/gen/lp_helmet.html').read().replace('<helmet>', '<helmet>\n<meta name="robots" content="noindex, nofollow">', 1).replace('</style>', '''.fi{display:block;width:100%;box-sizing:border-box;margin-top:8px;height:50px;border:1px solid #D6CCB8;background:#FFFFFF;padding:0 14px;font:400 16px Jost,sans-serif;color:#0D0F0E;border-radius:2px}
.fl{display:block;font-size:11px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:#55574F}
.chk{display:flex;gap:12px;align-items:baseline}
</style>''')
CAL = 'https://calendly.com/surosekarki/new-meeting'
M = '#BFC3B8'
L = 'rgba(201,162,74,.28)'
LOGO = '<a href="#" aria-label="Avelora Digital" style="display:flex;flex-direction:column;align-items:flex-start;line-height:1"><span class="d" style="font-size:30px;font-weight:400;letter-spacing:.34em">AVELORA</span><span style="font-size:9px;font-weight:400;letter-spacing:.62em;color:#C9A24A;margin-top:7px">DIGITAL</span></a>'
TICK = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" style="flex:none;transform:translateY(2px)"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#C9A24A" stroke-width="2"/></svg>'

def form(fid, heading):
    return f'''<form id="{fid}" style="background:#F4EEE1;color:#0D0F0E;padding:40px;box-sizing:border-box;box-shadow:0 40px 90px rgba(0,0,0,.45);display:flex;flex-direction:column;gap:18px">
<div><p class="k" style="color:#8A6A22">Free · 30 minutes · No obligation</p>
<h2 class="d" style="font-size:38px;margin:12px 0 0;line-height:1.1">{heading}</h2></div>
<label class="fl">Full name<input class="fi" type="text" autocomplete="name" required></label>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">
<label class="fl">Work email<input class="fi" type="email" autocomplete="email" required></label>
<label class="fl">Phone<input class="fi" type="tel" autocomplete="tel" required></label>
</div>
<label class="fl">Medspa website<input class="fi" type="url" placeholder="https://"></label>
<label class="fl">Monthly marketing budget<select class="fi" style="appearance:auto"><option value="">Choose one</option><option>Under $1,500</option><option>$1,500 to $3,000</option><option>$3,000 to $6,000</option><option>$6,000 to $10,000</option><option>$10,000+</option></select></label>
<button type="button" style="min-height:58px;background:#0D0F0E;color:#F4EEE1;border:none;cursor:pointer;font:500 13px Jost,sans-serif;letter-spacing:.24em;text-transform:uppercase;margin-top:6px">Get my free growth plan →</button>
<p style="font-size:12px;color:#55574F;margin:0;line-height:1.6">Surose reviews every request personally. By submitting, you agree to be contacted by call, text or email. Reply STOP to opt out. We never share your details.</p>
<div style="border-top:1px solid #D6CCB8;padding-top:16px;font-size:14px;color:#33363E">Prefer to pick a time now? <a href="{CAL}" target="_blank" rel="noopener" style="color:#8A6A22;border-bottom:1px solid #C9A24A">Book directly on Calendly</a></div>
</form>'''

pains = [("You're paying an agency, but the phone isn't ringing", "Monthly reports full of clicks and impressions, but no more booked consultations than last year."),
         ("Competitors outrank you for \"Botox near me\"", "Newer clinics show up first on Google and Maps, even though your injectors are better."),
         ("Your ads keep getting rejected", "Google and Meta flag Botox, before-and-after and body-image ads, and your account is at risk."),
         ("You can't tell what's actually working", "No one can say which channel, keyword or treatment brought your last ten new patients.")]
gets = [("Website and Google audit", "Speed, treatment pages, tracking and how Google sees your site."),
        ("Local ranking check", "Where you rank on Google Maps across your area, compared with your top 3 competitors."),
        ("Ads and compliance review", "What's wasting budget and what could get your ads or accounts flagged."),
        ("Your 90-day growth plan", "The services, ad budget and month-by-month steps, written for your clinic. Yours to keep, whether or not you hire us.")]
steps = [("Request your plan", "Fill in the short form or pick a time on Calendly. It takes under a minute."),
         ("30-minute call with Surose", "We review your website, Google Business Profile and ads together, and talk through your goals and treatments."),
         ("Get your plan, start when ready", "You receive the written plan. If you want our help, we start month to month, with no lock-in contract.")]
services = ["Medspa website design", "Medspa SEO", "Local SEO &amp; Google Maps", "Google Ads", "Meta Ads", "SEM", "Content writing", "GEO (AI search)"]
compare = [("Who they work with", "Medspas and aesthetic clinics only", "Dentists, plumbers, restaurants…"),
           ("What they report", "Calls, leads and booked consultations", "Clicks and impressions"),
           ("Healthcare ad rules", "Built in: HIPAA, FTC, Google, Meta", "Learned after your ads are rejected"),
           ("Contract", "Month to month", "6 to 12 month lock-in"),
           ("Who runs your account", "The founder leads your strategy", "A junior account manager")]
faqs = [("How much does it cost to work with Avelora?", "It depends on the services and your ad budget, so we quote after the free consultation. Every plan runs month to month with no lock-in contract, and ad spend is separate from our fee."),
        ("Is the consultation really free?", "Yes. The call and the 90-day growth plan are free, with no obligation. Many clinics use the plan with their current team."),
        ("We already have an agency. Is this still worth it?", "Yes. A second opinion often finds wasted ad spend, missing treatment pages or tracking problems. You'll see exactly what to ask your current agency to fix."),
        ("How quickly will we see results?", "Google Ads can bring leads within the first few weeks. SEO and Local SEO usually show ranking gains in 3 to 6 months, and competitive treatments in big cities can take longer."),
        ("Do you work with medspas in my state?", "Yes. Avelora Digital works with medspas and aesthetic clinics across the United States, remotely, with calls and reporting on your schedule."),
        ("Is our patient data safe?", "Yes. We set up HIPAA-aware tracking, so patient health information is never sent to ad platforms or analytics tools.")]

pain_html = '\n'.join(f'<div style="border:1px solid {L};padding:32px;box-sizing:border-box"><h3 class="d" style="font-size:30px;margin:0 0 10px;line-height:1.15">{t}</h3><p style="font-size:15px;color:{M};margin:0">{d}</p></div>' for t, d in pains)
get_html = '\n'.join(f'<div style="border-top:1px solid #C9A24A;padding-top:20px"><div class="d" style="font-size:20px;font-style:italic;color:#8A6A22">0{i}</div><h3 class="d" style="font-size:30px;margin:6px 0 8px">{t}</h3><p style="font-size:15px;color:#55574F;margin:0">{d}</p></div>' for i, (t, d) in enumerate(gets, 1))
step_html = '\n'.join(f'<li style="border-top:1px solid #C9A24A;padding-top:28px"><div class="d" style="font-size:64px;line-height:1;color:#C9A24A">{i}</div><h3 class="d" style="font-size:34px;margin:16px 0 10px">{t}</h3><p style="font-size:15px;color:{M};margin:0">{d}</p></li>' for i, (t, d) in enumerate(steps, 1))
svc_html = '<span style="color:#C9A24A">·</span>'.join(f'<span>{s}</span>' for s in services)
cmp_html = '\n'.join(f'<tr><th scope="row" style="text-align:left;font-weight:400;padding:20px 16px 20px 0;border-bottom:1px solid {L};color:{M}">{a}</th><td style="padding:20px 16px;border-bottom:1px solid {L};color:#F4EEE1">{b}</td><td style="padding:20px 0 20px 16px;border-bottom:1px solid {L};color:#9DA196">{c}</td></tr>' for a, b, c in compare)
faq_html = '\n'.join(f'<details style="border-bottom:1px solid {L};padding:22px 0"{" open" if i == 0 else ""}><summary class="d" style="font-size:26px;cursor:pointer"><h3 style="display:inline;font:inherit;margin:0">{q}</h3></summary><p style="color:{M};margin:12px 0 0;max-width:680px">{a}</p></details>' for i, (q, a) in enumerate(faqs))

body = f'''<div style="font-family:Jost,system-ui,sans-serif;font-weight:300;color:#F4EEE1;background:#0D0F0E;font-size:17px;line-height:1.75">

<div class="dk" style="background:#0B211A;color:#F4EEE1">
<!-- TOP BAR: no navigation, one action -->
<header style="border-bottom:1px solid {L}">
<div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;min-height:84px">
{LOGO}
<div style="display:flex;gap:28px;align-items:center;flex-wrap:wrap"><span style="font-size:13px;color:{M}">Free 30-minute consultation</span><a href="{CAL}" target="_blank" rel="noopener" class="cta" style="min-height:44px;padding:0 22px;background:#C9A24A;color:#0D0F0E">Pick a time</a></div>
</div>
</header>

<!-- HERO + FORM -->
<section class="wrap" style="padding-top:72px;padding-bottom:104px;display:flex;flex-wrap:wrap;gap:72px;align-items:flex-start">
<div style="flex:1.15 1 560px;min-width:0;padding-top:12px">
<p class="k">For medspa &amp; aesthetic clinic owners</p>
<h1 class="d" style="font-size:64px;line-height:1.05;margin:28px 0 28px">Fill your treatment calendar with patients from <em style="color:#C9A24A">Google, Meta and AI search.</em></h1>
<p style="font-size:19px;color:{M};margin:0 0 36px;max-width:580px">Avelora Digital is a compliance-first medspa marketing agency. Get a free 30-minute consultation and a 90-day growth plan built for your clinic: what to fix, what to run and what it should cost.</p>
<ul style="list-style:none;margin:0 0 44px;padding:0;display:flex;flex-direction:column;gap:14px;font-size:16px">
<li class="chk">{TICK}<span><strong style="font-weight:500">Medspas only.</strong> Built around Botox, fillers, lasers and body treatments.</span></li>
<li class="chk">{TICK}<span><strong style="font-weight:500">Compliance-first.</strong> Ads and tracking checked against HIPAA, FTC, Google and Meta rules.</span></li>
<li class="chk">{TICK}<span><strong style="font-weight:500">Month to month.</strong> No lock-in contract, ever.</span></li>
</ul>
<div style="display:flex;gap:40px;flex-wrap:wrap;border-top:1px solid {L};padding-top:28px">
<div><div class="d" style="font-size:48px;line-height:1;color:#C9A24A">+36%</div><p style="font-size:13px;color:{M};margin:8px 0 0;max-width:170px">phone clicks for a New York medspa client</p></div>
<div><div class="d" style="font-size:48px;line-height:1">Top 3</div><p style="font-size:13px;color:{M};margin:8px 0 0;max-width:170px">in Google's local results for "medical spa in new york"</p></div>
<div><div class="d" style="font-size:48px;line-height:1">6+ yrs</div><p style="font-size:13px;color:{M};margin:8px 0 0;max-width:170px">SEO experience, led by founder Surose Karki</p></div>
</div>
</div>
<div style="flex:1 1 420px;min-width:0;max-width:500px">
{form("get-plan", "Get your free medspa growth plan")}
</div>
</section>
</div>

<!-- COMPLIANCE STRIP -->
<div style="background:#0D0F0E;border-top:1px solid {L};border-bottom:1px solid {L};padding:24px 0">
<div class="wrap" style="display:flex;justify-content:space-between;gap:16px 40px;flex-wrap:wrap;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:{M}">
<span>✦ HIPAA-aware tracking</span><span>✦ FTC-compliant reviews</span><span>✦ Google healthcare ad policy</span><span>✦ Meta health ad rules</span>
</div>
</div>

<!-- PAIN -->
<section class="wrap" style="padding-top:140px;padding-bottom:140px">
<div style="max-width:820px;margin-bottom:56px"><p class="k">Sound familiar?</p><h2 class="d" style="font-size:60px;margin:24px 0 0">Most medspas aren't short on skill. They're short on <em style="color:#C9A24A">booked consultations.</em></h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px">
{pain_html}
</div>
<div style="margin-top:56px;display:flex;gap:32px;align-items:center;flex-wrap:wrap"><a href="#get-plan" class="cta" style="background:#C9A24A;color:#0D0F0E">Get my free growth plan</a><span style="font-size:14px;color:{M}">Takes under a minute. No obligation.</span></div>
</section>

<!-- PROOF -->
<section class="dk" style="background:#16233B;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:80px;align-items:center">
<div style="flex:1 1 340px;min-width:0;max-width:440px"><div style="aspect-ratio:4/5;border-radius:999px 999px 0 0;overflow:hidden;border:1px solid rgba(201,162,74,.45)"><img src="/_blob/3a2e78aea5cd1c114d9a35700a3b06fc" alt="Elegant medspa waiting lounge (illustrative photo)" style="display:block;width:100%;height:100%;object-fit:cover"></div></div>
<div style="flex:1.3 1 520px;min-width:0">
<p class="k">Client result · Medspa · New York, NY</p>
<h2 class="d" style="font-size:56px;margin:24px 0 24px">How a New York medspa turned local search into <em style="color:#C9A24A">more phone calls</em></h2>
<p style="color:{M};margin:0 0 40px;max-width:560px">In one of America's most competitive medspa markets, Avelora rebuilt the clinic's local SEO, treatment content and Google reviews around New York search intent.</p>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid {L}">
<div style="padding:24px 16px 0 0"><div class="d" style="font-size:56px;line-height:1;color:#C9A24A">+36%</div><p style="font-size:13px;color:{M};margin:8px 0 0">phone clicks from the website</p></div>
<div style="padding:24px 16px 0;border-left:1px solid {L}"><div class="d" style="font-size:56px;line-height:1">+14.9%</div><p style="font-size:13px;color:{M};margin:8px 0 0">Google Business Profile calls vs Oct 2025</p></div>
<div style="padding:24px 0 0 16px;border-left:1px solid {L}"><div class="d" style="font-size:56px;line-height:1">Top 3</div><p style="font-size:13px;color:{M};margin:8px 0 0">local results for "medical spa in new york"</p></div>
</div>
<p style="font-size:12px;color:#9DA196;margin:28px 0 0">Results from Google Analytics and Google Business Profile. Client name withheld for privacy. Individual results vary.</p>
</div>
</div>
</section>

<!-- WHAT YOU GET (light) -->
<div style="background:#F4EEE1;color:#0D0F0E">
<section class="wrap" style="padding-top:140px;padding-bottom:140px">
<div style="display:flex;flex-wrap:wrap;gap:48px;justify-content:space-between;align-items:flex-end;margin-bottom:56px">
<div style="flex:1 1 560px;min-width:0"><p class="k" style="color:#8A6A22">Your free consultation</p><h2 class="d" style="font-size:60px;margin:24px 0 0">What you'll walk away with, in 30 minutes</h2></div>
<a href="#get-plan" class="cta" style="background:#0D0F0E;color:#F4EEE1;border-color:#0D0F0E">Claim my free plan</a>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:40px">
{get_html}
</div>
</section>
</div>

<!-- HOW IT WORKS -->
<section class="wrap" style="padding-top:140px;padding-bottom:140px">
<div style="text-align:center;margin-bottom:72px"><p class="k">How it works</p><h2 class="d" style="font-size:60px;margin:24px auto 0;max-width:820px">Three simple steps. <em style="color:#C9A24A">No pressure.</em></h2></div>
<ol style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:48px">
{step_html}
</ol>
</section>

<!-- SERVICES STRIP -->
<div class="dk" style="background:#0D0F0E;border-top:1px solid {L};border-bottom:1px solid {L};padding:28px 0">
<div class="d" style="font-size:26px;font-style:italic;color:#C9A24A;display:flex;flex-wrap:wrap;gap:10px 28px;justify-content:center;padding:0 48px">{svc_html}</div>
</div>

<!-- COMPARISON -->
<section class="dk" style="background:#123329;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:80px">
<div style="flex:1 1 340px;min-width:0"><p class="k">Why clinics switch</p><h2 class="d" style="font-size:56px;margin:24px 0 24px">Avelora vs. a typical marketing agency</h2><p style="color:{M};margin:0">Generalist agencies learn healthcare rules on your budget. We start from them.</p></div>
<div style="flex:1.6 1 560px;min-width:0;overflow-x:auto">
<table style="width:100%;border-collapse:collapse;font-size:16px;min-width:520px">
<thead><tr><th style="text-align:left;padding:0 16px 16px 0;border-bottom:1px solid #C9A24A"><span class="k" style="color:#9DA196">&nbsp;</span></th><th style="text-align:left;padding:0 16px 16px;border-bottom:1px solid #C9A24A"><span class="k">Avelora Digital</span></th><th style="text-align:left;padding:0 0 16px 16px;border-bottom:1px solid #C9A24A"><span class="k" style="color:#9DA196">Typical agency</span></th></tr></thead>
<tbody>
{cmp_html}
</tbody>
</table>
</div>
</div>
</section>

<!-- FOUNDER -->
<section class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:80px;align-items:center">
<div style="flex:1 1 300px;min-width:0;max-width:380px"><div class="a3" style="aspect-ratio:4/5;border-radius:999px 999px 0 0;display:flex;align-items:flex-end;justify-content:center;padding-bottom:28px;box-sizing:border-box"><span style="font-size:11px;letter-spacing:.28em;text-transform:uppercase;color:#55574F">[Headshot of Surose Karki]</span></div></div>
<div style="flex:1.4 1 520px;min-width:0">
<p class="k">Who you'll speak with</p>
<blockquote class="d" style="font-size:40px;line-height:1.25;font-style:italic;margin:24px 0 28px">"Medspa owners don't need more clicks. They need more booked consultations, without putting their license or ad accounts at risk. That's the only thing I build for."</blockquote>
<p style="margin:0;font-size:15px"><strong style="font-weight:500">Surose Karki</strong> <span style="color:{M}">· Founder, Avelora Digital · 6+ years in SEO, 2 years focused on medspas</span></p>
</div>
</section>

<!-- FAQ -->
<section class="dk" style="background:#0B211A;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:80px">
<div style="flex:1 1 320px;min-width:0"><p class="k">Questions</p><h2 class="d" style="font-size:56px;margin:24px 0 0">Before you <em style="color:#C9A24A">book</em></h2></div>
<div style="flex:1.6 1 560px;min-width:0;border-top:1px solid {L}">
{faq_html}
</div>
</div>
</section>

<!-- FINAL CTA + FORM -->
<section class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:72px;align-items:center">
<div style="flex:1.1 1 520px;min-width:0">
<p class="k">Limited consultation slots each week</p>
<h2 class="d" style="font-size:72px;margin:24px 0 28px">Find out where your medspa is <em style="color:#C9A24A">losing patients.</em></h2>
<p style="color:{M};margin:0 0 32px;max-width:520px">Book your free 30-minute consultation with Surose Karki. You'll leave with a clear, written 90-day plan, whether or not you work with us.</p>
<a href="{CAL}" target="_blank" rel="noopener" class="cta" style="background:#C9A24A;color:#0D0F0E">Pick a time on Calendly</a>
</div>
<div style="flex:1 1 420px;min-width:0;max-width:500px">
{form("get-plan-2", "Or send your details and we'll call you")}
</div>
</section>

<!-- MINIMAL FOOTER -->
<footer style="border-top:1px solid {L};background:#0D0F0E">
<div class="wrap" style="padding-top:32px;padding-bottom:32px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:13px;color:#9DA196">
<span>© 2026 Avelora Digital · <a href="mailto:info@aveloradigital.com" style="color:#9DA196">info@aveloradigital.com</a></span>
<span><a href="#" style="color:#9DA196">Privacy policy</a> · <a href="#" style="color:#9DA196">Terms</a></span>
</div>
</footer>
</div>'''

H = 8020
doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Free Medspa Growth Plan | Avelora Digital</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{helmet}
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{H}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
P = '/home/claude/design/project/'
open(P + 'Landing.dc.html', 'w').write(doc)
c = json.load(open(P + 'canvas.json'))
pages = c.setdefault('pages', [])
if not any(p['id'] == 'landing' for p in pages):
    pages.append({"id": "landing", "name": "Landing pages"})
c['boards']['Landing.dc.html'] = {"x": 0, "y": 0, "w": 1440, "h": H, "title": "Ads landing page: Free medspa growth plan", "expand": "fill", "page": "landing"}
if 'Landing.dc.html' not in c['order']:
    c['order'].append('Landing.dc.html')
json.dump(c, open(P + 'canvas.json', 'w'))
t = re.sub(r'<[^>]+>', ' ', re.sub(r'<helmet>.*?</helmet>|<script.*?</script>', '', doc, flags=re.S))
print('words', len(t.split()))
