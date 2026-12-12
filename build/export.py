import re, glob, os, shutil
SRC = '/home/claude/design/project/'
OUT = '/home/claude/site/avelora-digital/'
MOBILE = '''
@media (max-width:900px){
.wrap{padding-left:24px!important;padding-right:24px!important}
h1.d{font-size:46px!important}
h2.d{font-size:40px!important}
p.d,blockquote.d{font-size:28px!important}
header .wrap{grid-template-columns:1fr!important;justify-items:center;padding-top:16px!important;padding-bottom:16px!important}
header nav,header .wrap>div{justify-content:center!important;gap:20px!important}
section[style*="padding-top:160px"]{padding-top:96px!important;padding-bottom:96px!important}
section .wrap[style*="padding-top:140px"]{padding-top:96px!important;padding-bottom:96px!important}
div[style*="left:-48px"]{left:16px!important;bottom:16px!important}
div[style*="font-size:180px"]{font-size:44px!important}
div[style*="font-size:150px"]{font-size:88px!important}
div[style*="font-size:96px"]{font-size:64px!important}
div[style*="repeat(2,minmax(0,1fr))"],div[style*="repeat(3,minmax(0,1fr))"],form[style*="repeat(2,minmax(0,1fr))"]{grid-template-columns:1fr!important}
div[style*="font-size:80px"],div[style*="font-size:72px"]{font-size:56px!important}
div[style*="min-height:520px"]{min-height:380px!important}
div[style*="bottom:-56px"]{position:relative!important;left:16px!important;bottom:0!important;margin-top:-48px;display:inline-block}
}
html{scroll-behavior:smooth}
'''
BLOBS = {'c2045697f31fd4e13f9da2389ef4ffbb': 'nyc-local-pack.png', 'bebc476eec52a0083c4fa0ed5005f451': 'nyc-gbp-calls.png', '4f412a3385c23883c5be1cbd31785fed': 'nyc-ga4-tel-clicks.png', '3a2e78aea5cd1c114d9a35700a3b06fc': 'medspa-lounge.jpg'}
import json as _json, sys as _sys
_sys.path.insert(0, '/home/claude/gen')
from content2 import SERVICES as _SV
SITE = 'https://aveloradigital.com/'
ORG = {"@type": ["Organization", "ProfessionalService"], "@id": SITE + "#org", "name": "Avelora Digital", "url": SITE,
       "email": "info@aveloradigital.com", "founder": {"@type": "Person", "name": "Surose Karki"},
       "areaServed": {"@type": "Country", "name": "United States"},
       "description": "Compliance-first medspa marketing agency: website design, SEO, local SEO, Google Ads, Meta ads, content writing, GEO and SEM for medspas and aesthetic clinics."}
HOME_FAQ = []
def _faq(pairs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
def _clean(t):
    import html as _h, re as _r
    return _h.unescape(_r.sub('<[^>]+>', '', t))
META = {}
for _s in _SV:
    slug = _s['file'] + '.html'
    graph = [ORG,
             {"@type": "Service", "name": _clean(_s['h1']), "serviceType": _clean(_s['name']), "provider": {"@id": SITE + "#org"},
              "areaServed": {"@type": "Country", "name": "United States"}, "audience": {"@type": "BusinessAudience", "name": "Medspas and aesthetic clinics"},
              "url": SITE + slug, "description": _clean(_s['meta'])},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
                 {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "#expertise"},
                 {"@type": "ListItem", "position": 3, "name": _clean(_s['short']), "item": SITE + slug}]},
             _faq([(_clean(q), _clean(a)) for q, a in _s['faq']])]
    META[_s['file'] + '.dc.html'] = (_clean(_s['meta']), graph)

def conv(src):
    s = open(src).read()
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    key = os.path.basename(src)
    if key in META:
        desc, graph = META[key]
    elif key == 'Main.dc.html':
        desc = "Avelora Digital is a compliance-first medspa marketing agency. We build medspa websites, rank clinics on Google and Maps, and run Google and Meta ads."
        import html as _h
        qa = re.findall(r'<details[^>]*><summary[^>]*><h3[^>]*>(.*?)</h3></summary><p[^>]*>(.*?)</p>', s)
        graph = [ORG, {"@type": "WebSite", "url": SITE, "name": "Avelora Digital"}, _faq([(_h.unescape(q), _h.unescape(a)) for q, a in qa])]
    elif key == 'Case.dc.html':
        desc = "How a New York medspa grew phone calls from Google with local SEO and keyword-driven content: +36% phone clicks, +14.9% Business Profile calls, top 3 local results."
        graph = [ORG, {"@type": "Article", "headline": "How a New York medspa turned local search into more phone calls", "author": {"@type": "Person", "name": "Surose Karki"}, "publisher": {"@id": SITE + "#org"}}]
    elif key == 'Landing.dc.html':
        desc = "Free 30-minute consultation and 90-day growth plan for medspa and aesthetic clinic owners, from Avelora Digital."
        graph = [ORG]
    else:
        desc = "Medspa marketing case studies from Avelora Digital, with real numbers and screenshots from Google's own tools."
        graph = [ORG]
    ld = _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace('</', '<\\/')
    desc = desc.replace('"', '&quot;')
    helm = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1).replace('</style>', MOBILE + '</style>')
    body = re.sub(r'<helmet>.*?</helmet>', '', re.search(r'<x-dc>(.*?)</x-dc>', s, re.S).group(1), flags=re.S)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<script type="application/ld+json">{ld}</script>
{helm.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
'''
    html = re.sub(r'href="Main\.dc\.html', 'href="index.html', html)
    html = re.sub(r'href="(service-[a-z-]+)\.dc\.html', r'href="\1.html', html)
    html = html.replace('href="CaseStudies.dc.html', 'href="case-studies.html').replace('href="Case.dc.html', 'href="case-study-new-york-medspa.html')
    for blob, name in BLOBS.items():
        html = html.replace('/_blob/' + blob, 'images/' + name)
    return html

keep = os.path.join(OUT, 'thank-you.html')
ty = open(keep).read() if os.path.exists(keep) else None
toml = open(os.path.join(OUT, 'netlify.toml')).read()
shutil.rmtree(OUT); os.makedirs(OUT)
open(OUT + 'netlify.toml', 'w').write(toml)
if ty: open(OUT + 'thank-you.html', 'w').write(ty)
open(OUT + 'index.html', 'w').write(conv(SRC + 'Main.dc.html'))
for f in sorted(glob.glob(SRC + 'service-*.dc.html')):
    open(OUT + os.path.basename(f).replace('.dc.html', '.html'), 'w').write(conv(f))
open(OUT + 'case-studies.html', 'w').write(conv(SRC + 'CaseStudies.dc.html'))
open(OUT + 'case-study-new-york-medspa.html', 'w').write(conv(SRC + 'Case.dc.html'))
os.makedirs(OUT + 'images', exist_ok=True)
for n in BLOBS.values(): shutil.copy('/home/claude/cs/' + n, OUT + 'images/' + n)
# Netlify form on homepage
p = OUT + 'index.html'; s = open(p).read()
s = s.replace('<form style="flex:1 1 480px;min-width:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 32px">',
  '<form name="consultation" method="POST" data-netlify="true" netlify-honeypot="company-url" action="/thank-you.html" style="flex:1 1 480px;min-width:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 32px"><input type="hidden" name="form-name" value="consultation"><p style="display:none"><label>Leave blank<input name="company-url"></label></p>', 1)
names = iter(['name', 'medspa', 'email', 'phone', 'website'])
s = re.sub(r'<input type="(text|email|tel|url)" style="display:block', lambda m: f'<input type="{m.group(1)}" name="{next(names)}" style="display:block', s)
s = s.replace('<button type="button" class="cta"', '<button type="submit" class="cta"')
open(p, 'w').write(s)
# --- Ads landing page (noindex) ---
LP = OUT + 'free-growth-plan.html'
s = conv(SRC + 'Landing.dc.html')
UTM = ''.join(f'<input type="hidden" name="{k}">' for k in ['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid','landing_page'])
def _form(m):
    fid = m.group(1)
    return (f'<form id="{fid}" name="ads-consultation" method="POST" data-netlify="true" netlify-honeypot="company-url" action="/thank-you.html" '
            f'<input type="hidden" name="form-name" value="ads-consultation"><p style="display:none"><label>Leave blank<input name="company-url"></label></p>{UTM}').replace('action="/thank-you.html" <input', 'action="/thank-you.html" style="{STYLE}"><input')
forms = re.findall(r'<form id="([^"]+)" style="([^"]+)">', s)
for fid, st in forms:
    s = s.replace(f'<form id="{fid}" style="{st}">', _form(re.match(r'(.*)', fid)).replace('{STYLE}', st), 1)
for t, n in [('text', 'name'), ('email', 'email'), ('tel', 'phone'), ('url', 'website')]:
    s = s.replace(f'<input class="fi" type="{t}"', f'<input class="fi" name="{n}" type="{t}"')
s = s.replace('<select class="fi"', '<select class="fi" name="budget"')
s = s.replace('<button type="button" style="min-height:58px', '<button type="submit" style="min-height:58px')
STICKY = """<a href="https://calendly.com/surosekarki/new-meeting" target="_blank" rel="noopener" class="lp-sticky">Book your free consultation</a>
<script>(function(){var p=new URLSearchParams(location.search);document.querySelectorAll('form[name="ads-consultation"]').forEach(function(f){['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(function(k){var v=p.get(k)||sessionStorage.getItem(k)||'';if(p.get(k))try{sessionStorage.setItem(k,v)}catch(e){}if(f.elements[k])f.elements[k].value=v;});if(f.elements.landing_page)f.elements.landing_page.value=location.href;});})();</script>
"""
s = s.replace('</body>', STICKY + '</body>')
s = s.replace('</style>', '.lp-sticky{display:none}@media (max-width:900px){.lp-sticky{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:50;min-height:54px;align-items:center;justify-content:center;background:#C9A24A;color:#0D0F0E;font:500 13px Jost,sans-serif;letter-spacing:.2em;text-transform:uppercase;box-shadow:0 10px 30px rgba(0,0,0,.4)}body{padding-bottom:78px}h1.d{font-size:42px!important}}</style>', 1)
open(LP, 'w').write(s)
print('exported', sorted(os.listdir(OUT)))

# --- Google Tag Manager (GTM-PNC3M67C) on every exported page ---
GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-PNC3M67C');</script>
<!-- End Google Tag Manager -->"""
GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-PNC3M67C"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->"""
for _f in glob.glob(OUT + '*.html'):
    _h = open(_f).read()
    if 'GTM-PNC3M67C' not in _h:
        _h = _h.replace('<head>', '<head>\n' + GTM_HEAD, 1).replace('<body>', '<body>\n' + GTM_BODY, 1)
        open(_f, 'w').write(_h)
print('GTM added')

# --- sitemap.xml + robots.txt (landing page and thank-you are noindex, so left out of the sitemap) ---
import datetime as _dt
_today = _dt.date.today().isoformat()
_pages = [('', '1.0'), ('case-studies.html', '0.7'), ('case-study-new-york-medspa.html', '0.6')]
_pages[1:1] = [(os.path.basename(f), '0.8') for f in sorted(glob.glob(OUT + 'service-*.html'))]
_urls = '\n'.join(f'  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{_today}</lastmod>\n    <priority>{pr}</priority>\n  </url>' for p, pr in _pages)
open(OUT + 'sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{_urls}\n</urlset>\n')
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
print('sitemap + robots written')

# --- WhatsApp floating button on every page ---
WA_NUM = '9779851356616'
WA_TEXT = 'Hi Surose, I found Avelora Digital on your website and I would like to talk about marketing for my medspa.'
import urllib.parse as _up
WA_URL = f'https://wa.me/{WA_NUM}?text=' + _up.quote(WA_TEXT)
WA_CSS = '''<style>
.wa-btn{position:fixed;right:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:10px;height:56px;padding:0 20px 0 16px;border-radius:999px;background:#25D366;color:#0D0F0E;font:500 14px Jost,system-ui,sans-serif;letter-spacing:.04em;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.35);transition:transform .2s ease,box-shadow .2s ease}
.wa-btn:hover{transform:translateY(-2px);box-shadow:0 14px 36px rgba(0,0,0,.45)}
.wa-btn svg{width:26px;height:26px;flex:none}
@media (max-width:900px){.wa-btn{right:16px;bottom:16px;width:56px;padding:0;justify-content:center}.wa-btn span{display:none}.has-sticky .wa-btn{bottom:80px}}
</style>'''
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#0D0F0E" d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75A12.96 12.96 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3Zm0 23.62c-1.98 0-3.92-.53-5.61-1.54l-.4-.24-3.97 1.04 1.06-3.87-.26-.4A10.6 10.6 0 0 1 5.4 16c0-5.86 4.77-10.63 10.64-10.63 5.86 0 10.6 4.77 10.6 10.63 0 5.87-4.76 10.62-10.6 10.62Zm5.83-7.96c-.32-.16-1.89-.93-2.18-1.04-.3-.1-.5-.16-.72.16-.21.32-.82 1.04-1 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.21-.18-.32-.02-.5.14-.65.15-.14.32-.37.48-.56.16-.19.21-.32.32-.53.1-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.3.16.2 2.25 3.43 5.44 4.8.76.33 1.35.53 1.81.67.76.24 1.46.2 2 .12.61-.09 1.89-.77 2.15-1.52.27-.74.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37Z"/></svg>'
WA_HTML = (f'<a href="{WA_URL}" target="_blank" rel="noopener" class="wa-btn" id="whatsapp-button" aria-label="Chat with Avelora Digital on WhatsApp" '
           "onclick=\"window.dataLayer=window.dataLayer||[];dataLayer.push({event:'whatsapp_click',page_path:location.pathname});\">"
           f'{WA_SVG}<span>Chat on WhatsApp</span></a>')
for _f in glob.glob(OUT + '*.html'):
    _h = open(_f).read()
    if 'whatsapp-button' in _h:
        continue
    _h = _h.replace('</head>', WA_CSS + '\n</head>', 1).replace('</body>', WA_HTML + '\n</body>', 1)
    if 'lp-sticky' in _h:
        _h = _h.replace('<body>', '<body class="has-sticky">', 1)
    open(_f, 'w').write(_h)
print('WhatsApp button added')
