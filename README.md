# Linjun Qi / 漆琳君

Bilingual personal website for a Chinese medicine physician. Chinese is the default; English is available at `/en.html`.

- Website: https://qilinjun.duckdns.org/
- Source and publishing repository: https://github.com/zcha621/qilinjun
- Template: [Read Only by HTML5 UP](https://html5up.net/read-only), adapted under CC BY 3.0. Attribution is retained in the site footer and LICENSE.txt.

## Edit and publish

Edit `index.html` (Chinese), `en.html` (English), and `assets/css/physician.css`. Keep both language versions consistent. Commit and push to `main`; GitHub Pages publishes the repository root. No build step or server is required.

`assets/css/template.css` contains the adapted template foundation. The site uses local system fonts, local assets and native navigation, with no contact-form backend or third-party analytics. Navigation and language switching work without JavaScript.

## Preview locally

```sh
python -m http.server 8765 --bind 127.0.0.1
```

Open http://127.0.0.1:8765/ and http://127.0.0.1:8765/en.html.

## Domain

DuckDNS IPv4 for `qilinjun` must be `185.199.108.153`, not a local PC IP. Avoid a dynamic updater that changes this record to the PC's address. GitHub Pages is configured for `main`, folder `/`, with `qilinjun.duckdns.org` as the custom domain. Enable Enforce HTTPS after GitHub issues the certificate.

## Content

The biography is based on the supplied résumé. The hospital position is presented as past employment (August 2022–August 2026). Current clinic and appointment details are intentionally unpublished. There are no research/publication pages, raw CVs, certificate scans, personal phone/email or patient photographs.

The portrait and personal biography were supplied for this profile and are not reusable stock assets from the HTML5 UP template.
