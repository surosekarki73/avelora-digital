import json, sys
sys.path.insert(0, '/home/claude/gen')
from content import SERVICES

G = '/home/claude/gen/'
helmet = open(G + 'helmet.html').read()
header = open(G + 'header.html').read()
footer = open(G + 'footer.html').read()
header = (header.replace('href="#expertise"', 'href="Main.dc.html#expertise"')
                .replace('href="#work"', 'href="Main.dc.html#work"')
                .replace('href="#journal"', 'href="Main.dc.html#journal"')
                .replace('<a href="#" aria-label="Avelora Digital home"', '<a href="Main.dc.html" aria-label="Avelora Digital home"'))
BY = {s['file']: s for s in SERVICES}
MUTED = '#BFC3B8'
H = 8300

def page(s):
    other = 'a2' if s['art'] == 'a1' else 'a1'
    strip = '<span style="color:#C9A24A">·</span>'.join(f'<span>{x}</span>' for x in s['strip'])
    inc = '\n'.join(
        f'<div style="display:grid;grid-template-columns:64px 1fr;gap:24px;align-items:baseline;padding:32px 0;border-bottom:1px solid #2E4A3F">'
        f'<span style="font-size:13px;letter-spacing:.2em;color:#C9A24A">0{i}</span><div><h3 class="d" style="font-size:36px;margin:0">{t}</h3>'
        f'<p style="font-size:15px;color:{MUTED};margin:10px 0 0">{d}</p></div></div>'
        for i, (t, d) in enumerate(s['inc'], 1))
    roman = ['i.', 'ii.', 'iii.', 'iv.']
    proc = '\n'.join(
        f'<div><div class="d" style="font-size:22px;font-style:italic;color:#C9A24A">{r}</div><h3 class="d" style="font-size:40px;margin:12px 0 12px">{t}</h3>'
        f'<p style="font-size:15px;color:{MUTED};margin:0">{d}</p></div>'
        for r, (t, d) in zip(roman, s['proc']))
    spec = '\n'.join(
        f'<div style="border-top:1px solid #C9A24A;padding-top:20px"><h3 class="d" style="font-size:28px;margin:0 0 8px">{t}</h3>'
        f'<p style="font-size:15px;color:#55574F;margin:0">{d}</p></div>'
        for t, d in s['spec'])
    faq = '\n'.join(
        f'<details style="border-bottom:1px solid rgba(201,162,74,.28);padding:24px 0"{" open" if i == 0 else ""}>'
        f'<summary class="d" style="font-size:28px;cursor:pointer;list-style-position:outside">{q}</summary>'
        f'<p style="color:{MUTED};margin:14px 0 0;max-width:680px">{a}</p></details>'
        for i, (q, a) in enumerate(s['faq']))
    arts = ['a1', 'a2', 'a3']
    rel = '\n'.join(
        f'<a href="{r}.dc.html" style="display:block"><div class="{arts[i]}" style="aspect-ratio:4/3;border-radius:999px 999px 0 0"></div>'
        f'<p class="k" style="margin-top:24px">Expertise · {BY[r]["n"]}</p>'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-top:10px"><span class="d" style="font-size:36px">{BY[r]["name"]}</span><span aria-hidden="true" style="font-size:22px;color:#C9A24A">→</span></div></a>'
        for i, r in enumerate(s['rel']))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Avelora Digital: {s['title']}</title>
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
<nav aria-label="Breadcrumb" style="font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#9DA196;margin-bottom:72px"><a href="Main.dc.html" style="color:#9DA196">Home</a> <span style="color:#C9A24A">/</span> <a href="Main.dc.html#expertise" style="color:#9DA196">Expertise</a> <span style="color:#C9A24A">/</span> <span style="color:#F4EEE1">{s['short']}</span></nav>
<div style="display:flex;flex-wrap:wrap;gap:72px;align-items:flex-end">
<div style="flex:1 1 560px;min-width:0;padding-bottom:24px">
<p class="k">Expertise · {s['n']} · {s['name']}</p>
<h1 class="d" style="font-size:96px;margin:36px 0 36px">{s['h1']}</h1>
<p style="font-size:19px;max-width:540px;color:{MUTED};margin:0 0 48px">{s['sub']}</p>
<div style="display:flex;gap:40px;align-items:center;flex-wrap:wrap"><a href="#consult" class="cta" style="background:#C9A24A;color:#0D0F0E">Book a private consultation</a><a href="#included" class="link">What's included</a></div>
</div>
<div style="flex:1 1 400px;min-width:0;position:relative">
<div class="{s['art']}" style="aspect-ratio:4/5;border-radius:999px 999px 0 0;position:relative;overflow:hidden">
<svg viewBox="0 0 400 500" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><path d="M-20 360 C 80 300, 160 420, 260 340 S 420 260, 440 300" fill="none" stroke="#C9A24A" stroke-opacity=".45" stroke-width="1"/><path d="M-20 390 C 90 330, 170 450, 270 370 S 420 290, 440 330" fill="none" stroke="#C9A24A" stroke-opacity=".25" stroke-width="1"/></svg>
</div>
<div style="position:absolute;left:-48px;bottom:48px;background:#F4EEE1;color:#0D0F0E;padding:28px 32px;max-width:260px;box-shadow:0 30px 60px rgba(0,0,0,.3)">
<div class="d" style="font-size:56px">{s['stat']}</div>
<p style="font-size:13px;letter-spacing:.06em;color:#55574F;margin:6px 0 0">{s['statl']}</p>
</div>
</div>
</div>
</section>
</div>

<!-- STRIP -->
<div class="dk" style="background:#0D0F0E;border-top:1px solid rgba(201,162,74,.28);border-bottom:1px solid rgba(201,162,74,.28);overflow:hidden;white-space:nowrap;padding:28px 0">
<div class="d" style="font-size:36px;font-style:italic;color:#C9A24A;display:flex;gap:48px;justify-content:center">{strip}</div>
</div>

<!-- STATEMENT -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px;text-align:center">
<p class="k">Why it matters</p>
<p class="d" style="font-size:50px;line-height:1.2;max-width:1020px;margin:40px auto 0">{s['statement']}</p>
<div style="width:1px;height:96px;background:#C9A24A;margin:64px auto 0"></div>
</section>

<!-- INCLUDED -->
<section id="included" class="dk" style="background:#123329;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:96px">
<div style="flex:1 1 360px;min-width:0">
<p class="k">What's included</p>
<h2 class="d" style="font-size:64px;margin:28px 0 40px">{s['inc_h']}</h2>
<div class="{other}" style="aspect-ratio:3/4;border-radius:999px 999px 0 0;max-width:340px"></div>
</div>
<div style="flex:1.4 1 560px;min-width:0;border-top:1px solid #2E4A3F">
{inc}
</div>
</div>
</section>

<!-- PROCESS -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px">
<div style="text-align:center;margin-bottom:96px"><p class="k">How we work</p><h2 class="d" style="font-size:72px;margin:28px auto 0;max-width:900px">A clear path from <em style="color:#C9A24A">first call</em> to fuller books.</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:48px;border-top:1px solid #C9A24A;padding-top:48px">
{proc}
</div>
</section>

<!-- SPECIALIST (light) -->
<div style="background:#F4EEE1;color:#0D0F0E">
<section class="wrap" style="padding-top:160px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:96px;align-items:center">
<div class="a4" style="flex:1 1 380px;min-width:0;aspect-ratio:4/5;border-radius:0 0 999px 999px;display:flex;align-items:flex-start;justify-content:center;padding-top:80px;box-sizing:border-box"><span class="d" style="font-size:44px;font-style:italic;color:#E8D9A8">Built for clinics</span></div>
<div style="flex:1.2 1 520px;min-width:0">
<p class="k" style="color:#8A6A22">Aesthetics, not everyone</p>
<h2 class="d" style="font-size:64px;margin:28px 0 48px">{s['spec_h']}</h2>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 48px">
{spec}
</div>
</div>
</section>
</div>

<!-- RESULT -->
<section class="dk" style="background:#16233B;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:72px;align-items:center">
<div style="flex:1 1 440px;min-width:0">
<p class="k">Client result · [Clinic], [City]</p>
<div class="d" style="font-size:150px;line-height:1;margin:28px 0 16px;color:#C9A24A">{s['res']}</div>
<p style="font-size:19px;color:{MUTED};margin:0 0 40px;max-width:440px">{s['resl']}</p>
<a href="Case.dc.html" class="link">Read the case study</a>
</div>
<blockquote style="flex:1 1 440px;min-width:0;margin:0;border-left:1px solid rgba(201,162,74,.5);padding-left:48px">
<p class="d" style="font-size:40px;line-height:1.25;font-style:italic;margin:0 0 28px">"[A short, specific quote from the client about this service.]"</p>
<footer class="k">[Name] · [Title, Clinic]</footer>
</blockquote>
</div>
</section>

<!-- FAQ -->
<section class="wrap" style="padding-top:160px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:96px">
<div style="flex:1 1 320px;min-width:0"><p class="k">Questions</p><h2 class="d" style="font-size:64px;margin:28px 0 0">{s['short']}, <em style="color:#C9A24A">answered.</em></h2></div>
<div style="flex:1.6 1 560px;min-width:0;border-top:1px solid rgba(201,162,74,.28)">
{faq}
</div>
</section>

<!-- RELATED -->
<section class="dk" style="background:#0B211A;color:#F4EEE1">
<div class="wrap" style="padding-top:140px;padding-bottom:140px">
<p class="k">Works beautifully with</p>
<h2 class="d" style="font-size:64px;margin:28px 0 64px">Services that <em style="color:#C9A24A">multiply</em> the results.</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px">
{rel}
</div>
</div>
</section>

<!-- CONSULT -->
<section id="consult" class="wrap" style="padding-top:160px;padding-bottom:160px;text-align:center">
<p class="k">Private consultation</p>
<h2 class="d" style="font-size:88px;margin:28px auto 32px;max-width:960px">Let's begin with a <em style="color:#C9A24A">conversation.</em></h2>
<p style="color:{MUTED};max-width:560px;margin:0 auto 48px">A complimentary 30-minute session, with an audit of your current marketing and a 90-day plan that's yours to keep.</p>
<a href="Main.dc.html#consult" class="cta" style="background:#C9A24A;color:#0D0F0E">Book your consultation</a>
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

out = '/home/claude/design/project/'
for s in SERVICES:
    open(out + s['file'] + '.dc.html', 'w').write(page(s))

c = json.load(open(out + 'canvas.json'))
c['pages'] = [{"id": "core", "name": "Core pages"}, {"id": "services", "name": "Service pages"}]
for k in list(c['boards']):
    c['boards'][k].setdefault('page', 'core')
for k in c['notes']:
    c['notes'][k].setdefault('page', 'core')
for i, s in enumerate(SERVICES):
    path = s['file'] + '.dc.html'
    c['boards'][path] = {"x": i * 1520, "y": 0, "w": 1440, "h": H, "title": f"Service {s['n']}: {s['name'].replace('&amp;', '&')}", "expand": "fill", "page": "services"}
    if path not in c['order']:
        c['order'].append(path)
c['boards']['Main.dc.html']['h'] = 11400
json.dump(c, open(out + 'canvas.json', 'w'))
print('ok', len(SERVICES))
