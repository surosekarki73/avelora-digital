import json, sys, re
sys.path.insert(0, '/home/claude/gen')
from content2 import SERVICES

G = '/home/claude/gen/'
OUT = '/home/claude/design/project/'
helmet = open(G + 'helmet.html').read()
header = open(G + 'header.html').read()
footer = open(G + 'footer.html').read()
header = (header.replace('href="#expertise"', 'href="Main.dc.html#expertise"')
                .replace('href="#work"', 'href="CaseStudies.dc.html"')
                .replace('href="#journal"', 'href="Main.dc.html#journal"')
                .replace('href="#consult"', 'href="#consult"')
                .replace('<a href="#" aria-label="Avelora Digital home"', '<a href="Main.dc.html" aria-label="Avelora Digital home"'))
BY = {s['file']: s for s in SERVICES}
M = '#BFC3B8'
LINE = 'rgba(201,162,74,.28)'
ARC = '<svg viewBox="0 0 400 500" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><path d="M-20 360 C 80 300, 160 420, 260 340 S 420 260, 440 300" fill="none" stroke="#C9A24A" stroke-opacity=".45" stroke-width="1"/><path d="M-20 390 C 90 330, 170 450, 270 370 S 420 290, 440 330" fill="none" stroke="#C9A24A" stroke-opacity=".25" stroke-width="1"/></svg>'
H = 10400
CTA = {'service-web-design':'medspa website design','service-seo':'medspa SEO','service-local-seo':'local SEO','service-google-ads':'Google Ads','service-meta-ads':'Meta ads','service-content-writing':'medspa content writing','service-geo':'GEO','service-sem':'medspa SEM'}

def page(s):
    other = 'a2' if s['art'] == 'a1' else 'a1'
    strip = '<span style="color:#C9A24A">·</span>'.join(f'<span>{x}</span>' for x in s['strip'])
    defp = ''.join(f'<p style="color:{M};margin:0 0 20px;max-width:760px;margin-left:auto;margin-right:auto">{p}</p>' for p in s['def'][1:])
    inc = '\n'.join(
        f'<div style="display:grid;grid-template-columns:64px 1fr;gap:24px;align-items:baseline;padding:32px 0;border-bottom:1px solid #2E4A3F">'
        f'<span style="font-size:13px;letter-spacing:.2em;color:#C9A24A">0{i}</span><div><h3 class="d" style="font-size:34px;margin:0">{t}</h3>'
        f'<p style="font-size:15px;color:{M};margin:10px 0 0">{d}</p></div></div>'
        for i, (t, d) in enumerate(s['inc'], 1))
    treat = '\n'.join(
        f'<div style="border-top:1px solid {LINE};padding:24px 0"><h3 class="d" style="font-size:30px;margin:0 0 6px">{t}</h3><p style="font-size:15px;color:{M};margin:0">{d}</p></div>'
        for t, d in s['treat'])
    roman = ['i.', 'ii.', 'iii.', 'iv.']
    proc = '\n'.join(
        f'<li><div class="d" style="font-size:22px;font-style:italic;color:#C9A24A">{r}</div><h3 class="d" style="font-size:40px;margin:12px 0 12px">{t}</h3>'
        f'<p style="font-size:15px;color:{M};margin:0">{d}</p></li>'
        for r, (t, d) in zip(roman, s['proc']))
    comp = '\n'.join(
        f'<div style="border-top:1px solid #C9A24A;padding-top:20px"><h3 class="d" style="font-size:28px;margin:0 0 8px">{t}</h3>'
        f'<p style="font-size:15px;color:#55574F;margin:0">{d}</p></div>'
        for t, d in s['comp'])
    cost = ''.join(f'<li style="padding:16px 0;border-bottom:1px solid {LINE}">{c}</li>' for c in s['cost'])
    kpi = ''.join(f'<li style="padding:16px 0;border-bottom:1px solid {LINE}">{c}</li>' for c in s['kpi'])
    faq = '\n'.join(
        f'<details style="border-bottom:1px solid {LINE};padding:24px 0"{" open" if i == 0 else ""}>'
        f'<summary class="d" style="font-size:28px;cursor:pointer"><h3 style="display:inline;font:inherit;margin:0">{q}</h3></summary>'
        f'<p style="color:{M};margin:14px 0 0;max-width:680px">{a}</p></details>'
        for i, (q, a) in enumerate(s['faq']))
    arts = ['a1', 'a2', 'a3']
    rel = '\n'.join(
        f'<a href="{r}.dc.html" style="display:block"><div class="{arts[i]}" style="aspect-ratio:4/3;border-radius:999px 999px 0 0"></div>'
        f'<p class="k" style="margin-top:24px">Expertise · {BY[r]["n"]}</p>'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-top:10px"><span class="d" style="font-size:34px">{BY[r]["short"]}</span><span aria-hidden="true" style="font-size:22px;color:#C9A24A">→</span></div></a>'
        for i, r in enumerate(s['rel']))
    big, small = s['card']
    if s['proof']:
        proof = f'''<!-- PROOF -->
<section class="dk" style="background:#16233B;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:72px;align-items:center">
<div style="flex:1 1 440px;min-width:0">
<p class="k">Case study · Medspa · New York, NY</p>
<h2 class="d" style="font-size:60px;margin:28px 0 24px">{s['short']} results: a New York medspa</h2>
<p style="color:{M};margin:0 0 40px;max-width:520px">Avelora rebuilt a Manhattan medspa's SEO and local presence around New York search intent, with local landing pages, keyword-driven treatment content and a steady flow of Google reviews.</p>
<a href="Case.dc.html" class="link">Read the New York medspa case study</a>
</div>
<div style="flex:1 1 440px;min-width:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid {LINE}">
<div style="padding:28px 16px 0 0"><div class="d" style="font-size:60px;line-height:1;color:#C9A24A">+36%</div><p style="font-size:13px;color:{M};margin:10px 0 0">phone clicks from the website, Oct to Nov 2026</p></div>
<div style="padding:28px 16px 0;border-left:1px solid {LINE}"><div class="d" style="font-size:60px;line-height:1">+14.9%</div><p style="font-size:13px;color:{M};margin:10px 0 0">Google Business Profile calls vs Oct 2025</p></div>
<div style="padding:28px 0 0 16px;border-left:1px solid {LINE}"><div class="d" style="font-size:60px;line-height:1">Top 3</div><p style="font-size:13px;color:{M};margin:10px 0 0">local results for "medical spa in new york"</p></div>
</div>
</div>
</section>'''
    else:
        proof = ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{s['title']}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{helmet}
<div style="font-family:Jost,system-ui,sans-serif;font-weight:300;color:#F4EEE1;background:#0D0F0E;font-size:17px;line-height:1.75">

<div class="dk" style="background:#0B211A;color:#F4EEE1">
{header}

<!-- HERO -->
<section class="wrap" style="padding-top:56px;padding-bottom:120px">
<nav aria-label="Breadcrumb" style="font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#9DA196;margin-bottom:72px"><a href="Main.dc.html" style="color:#9DA196">Home</a> <span style="color:#C9A24A">/</span> <a href="Main.dc.html#expertise" style="color:#9DA196">Services</a> <span style="color:#C9A24A">/</span> <span style="color:#F4EEE1">{s['short']}</span></nav>
<div style="display:flex;flex-wrap:wrap;gap:72px;align-items:flex-end">
<div style="flex:1.3 1 600px;min-width:0;padding-bottom:24px">
<p class="k">Expertise · {s['n']} · {s['name']}</p>
<h1 class="d" style="font-size:84px;line-height:1.04;margin:32px 0 16px">{s['h1']}</h1>
<p class="d" style="font-size:36px;font-style:italic;color:#C9A24A;margin:0 0 32px">{s['slogan']}</p>
<p style="font-size:19px;max-width:600px;color:{M};margin:0 0 48px">{s['intro']}</p>
<div style="display:flex;gap:40px;align-items:center;flex-wrap:wrap"><a href="https://calendly.com/surosekarki/new-meeting" target="_blank" rel="noopener" class="cta" style="background:#C9A24A;color:#0D0F0E">Book a free consultation</a><a href="#included" class="link">What's included</a></div>
</div>
<div style="flex:1 1 380px;min-width:0;position:relative">
<div class="{s['art']}" style="aspect-ratio:4/5;border-radius:999px 999px 0 0;position:relative;overflow:hidden">{ARC}</div>
<div style="position:absolute;left:-48px;bottom:48px;background:#F4EEE1;color:#0D0F0E;padding:28px 32px;max-width:270px;box-shadow:0 30px 60px rgba(0,0,0,.3)">
<div class="d" style="font-size:52px;line-height:1">{big}</div>
<p style="font-size:13px;letter-spacing:.06em;color:#55574F;margin:8px 0 0">{small}</p>
</div>
</div>
</div>
</section>
</div>

<!-- STRIP -->
<div class="dk" style="background:#0D0F0E;border-top:1px solid {LINE};border-bottom:1px solid {LINE};overflow:hidden;white-space:nowrap;padding:28px 0">
<div class="d" style="font-size:34px;font-style:italic;color:#C9A24A;display:flex;gap:44px;justify-content:center">{strip}</div>
</div>

<!-- DEFINITION -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px;text-align:center">
<p class="k">The basics</p>
<h2 class="d" style="font-size:64px;margin:28px auto 36px;max-width:900px">{s['def_h']}</h2>
<p class="d" style="font-size:34px;line-height:1.3;max-width:980px;margin:0 auto 32px">{s['def'][0]}</p>
{defp}
<div style="width:1px;height:96px;background:#C9A24A;margin:48px auto 0"></div>
</section>

<!-- INCLUDED -->
<section id="included" class="dk" style="background:#123329;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:96px">
<div style="flex:1 1 360px;min-width:0">
<p class="k">What's included</p>
<h2 class="d" style="font-size:60px;margin:28px 0 40px">{s['inc_h']}</h2>
<div class="{other}" style="aspect-ratio:3/4;border-radius:999px 999px 0 0;max-width:340px"></div>
</div>
<div style="flex:1.4 1 560px;min-width:0;border-top:1px solid #2E4A3F">
{inc}
</div>
</div>
</section>

<!-- TREATMENTS -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px">
<div style="display:flex;flex-wrap:wrap;gap:48px;justify-content:space-between;align-items:flex-end;margin-bottom:56px">
<div style="flex:1 1 560px;min-width:0"><p class="k">By treatment</p><h2 class="d" style="font-size:60px;margin:28px 0 0">{s['treat_h']}</h2></div>
<p style="flex:0 1 380px;color:{M};margin:0">Every treatment has its own patients, search terms and advertising rules, so Avelora plans each one separately.</p>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));column-gap:56px">
{treat}
</div>
</section>

<!-- PROCESS -->
<section class="dk" style="background:#0B211A;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px">
<div style="text-align:center;margin-bottom:80px"><p class="k">Our process</p><h2 class="d" style="font-size:64px;margin:28px auto 0;max-width:900px">{s['proc_h']}</h2></div>
<ol style="list-style:none;margin:0;padding:48px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:48px;border-top:1px solid #C9A24A">
{proc}
</ol>
</div>
</section>

<!-- COMPLIANCE (light) -->
<div style="background:#F4EEE1;color:#0D0F0E">
<section class="wrap" style="padding-top:160px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:96px;align-items:center">
<div class="a4" style="flex:1 1 380px;min-width:0;aspect-ratio:4/5;border-radius:0 0 999px 999px;display:flex;align-items:flex-start;justify-content:center;padding-top:80px;box-sizing:border-box"><span class="d" style="font-size:44px;font-style:italic;color:#E8D9A8">Compliance first</span></div>
<div style="flex:1.2 1 520px;min-width:0">
<p class="k" style="color:#8A6A22">Healthcare rules</p>
<h2 class="d" style="font-size:60px;margin:28px 0 48px">{s['comp_h']}</h2>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 48px">
{comp}
</div>
<p style="font-size:14px;color:#55574F;margin:44px 0 0;border-left:1px solid #C9A24A;padding-left:20px">Avelora Digital is a marketing agency, not a law firm. Clinics confirm state-specific rules with their own counsel.</p>
</div>
</section>
</div>

<!-- COST + KPIs -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:96px">
<div style="flex:1 1 440px;min-width:0">
<p class="k">Pricing</p>
<h2 class="d" style="font-size:52px;margin:28px 0 24px">{s['cost_h']}</h2>
<p style="color:{M};margin:0 0 24px">Every plan is quoted after a free consultation and runs month to month, with no lock-in contract. The main factors are:</p>
<ul style="list-style:none;margin:0;padding:0;border-top:1px solid {LINE}">{cost}</ul>
</div>
<div style="flex:1 1 440px;min-width:0">
<p class="k">Reporting</p>
<h2 class="d" style="font-size:52px;margin:28px 0 24px">What we report every month</h2>
<p style="color:{M};margin:0 0 24px">Avelora reports in leads and booked patients, not impressions alone:</p>
<ul style="list-style:none;margin:0;padding:0;border-top:1px solid {LINE}">{kpi}</ul>
</div>
</section>

{proof}

<!-- WHY AVELORA -->
<section class="dk" style="background:#123329;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:72px;align-items:center">
<div style="flex:1.2 1 520px;min-width:0">
<p class="k">Why Avelora Digital</p>
<h2 class="d" style="font-size:56px;margin:28px 0 24px">A medspa-only agency, led by an SEO specialist</h2>
<p style="color:{M};margin:0 0 20px;max-width:600px">Avelora Digital was founded by Surose Karki, who has worked in SEO for more than 6 years and has focused on medspas and aesthetic clinics for the past 2. He leads every client strategy himself.</p>
<p style="color:{M};margin:0;max-width:600px">Avelora works only with medspas and aesthetic clinics in the United States, so every campaign starts from aesthetic search data and healthcare advertising rules, not a generic template.</p>
</div>
<div style="flex:1 1 380px;min-width:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px">
<div style="border-top:1px solid #C9A24A;padding-top:20px"><div class="d" style="font-size:56px;line-height:1;color:#C9A24A">6+</div><p class="k" style="margin-top:12px;color:{M}">Years in SEO</p></div>
<div style="border-top:1px solid #C9A24A;padding-top:20px"><div class="d" style="font-size:56px;line-height:1">100%</div><p class="k" style="margin-top:12px;color:{M}">Medspa and aesthetic focus</p></div>
<div style="border-top:1px solid #C9A24A;padding-top:20px"><div class="d" style="font-size:44px;line-height:1">Monthly</div><p class="k" style="margin-top:12px;color:{M}">Plans, no lock-in</p></div>
<div style="border-top:1px solid #C9A24A;padding-top:20px"><div class="d" style="font-size:44px;line-height:1">US-wide</div><p class="k" style="margin-top:12px;color:{M}">Clinics in every state</p></div>
</div>
</div>
</section>

<!-- FAQ -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:96px">
<div style="flex:1 1 320px;min-width:0"><p class="k">FAQ</p><h2 class="d" style="font-size:60px;margin:28px 0 0">{s['short']}: <em style="color:#C9A24A">frequently asked questions</em></h2></div>
<div style="flex:1.6 1 560px;min-width:0;border-top:1px solid {LINE}">
{faq}
</div>
</section>

<!-- RELATED -->
<section class="dk" style="background:#0B211A;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px">
<p class="k">Related services</p>
<h2 class="d" style="font-size:60px;margin:28px 0 64px">Services that work best with {CTA[s['file']]}</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px">
{rel}
</div>
</div>
</section>

<!-- CONSULT -->
<section id="consult" class="wrap" style="padding-top:160px;padding-bottom:160px;text-align:center">
<p class="k">Free consultation</p>
<h2 class="d" style="font-size:80px;margin:28px auto 32px;max-width:980px">Book a free {CTA[s['file']]} <em style="color:#C9A24A">consultation</em></h2>
<p style="color:{M};max-width:600px;margin:0 auto 48px">In 30 minutes, Surose Karki reviews your website, Google Business Profile and ads, and shows you where your medspa is losing patients and what to fix first. No obligation, no lock-in contract.</p>
<a href="https://calendly.com/surosekarki/new-meeting" target="_blank" rel="noopener" class="cta" style="background:#C9A24A;color:#0D0F0E">Book a free consultation</a>
</section>

{footer}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{H}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

for s in SERVICES:
    html = page(s)
    open(OUT + s['file'] + '.dc.html', 'w').write(html)
    body = re.sub(r'<helmet>.*?</helmet>', '', html, flags=re.S)
    body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
    body = re.sub(r'<!-- FOOTER -->.*?</footer>', '', body, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', body)
    print(s['file'], len(txt.split()), 'words; medspa x', txt.lower().count('medspa'))
