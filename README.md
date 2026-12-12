# Avelora Digital — website

Compliance-first marketing agency for medspas and aesthetic clinics. Live at https://aveloradigital.com

## Folders
- `site/` — the deployable static website (what Netlify publishes). Includes Netlify Forms, Google Tag Manager (GTM-PNC3M67C), Calendly links, WhatsApp button, `sitemap.xml` and `robots.txt`.
- `design/` — source pages from the Claude Design canvas (`*.dc.html`) and the canvas layout (`canvas.json`).
- `build/` — scripts that turn the design files into the static site (`export.py`) and build the landing page and service pages.

## Pages
- `/` homepage, 8 service pages, case studies, New York case study
- `/free-growth-plan` — ads landing page (noindex, not in sitemap)
- `/thank-you` — form confirmation (noindex)

## Deploying on Netlify
In Netlify, link this repository to the site and set **Publish directory** to `site` (no build command).
