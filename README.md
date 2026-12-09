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

DuckDNS IPv4 for `qilinjun` must be `185.199.108.153`, not a local PC IP. Avoid a dynamic updater that changes this record to the PC's address. GitHub Pages is configured for `main`, folder `/`, with `qilinjun.duckdns.org` as the custom domain. HTTPS is enabled and HTTP redirects to HTTPS.

## Content

The biography is based on the supplied résumé. The hospital position is presented as past employment (August 2022–August 2026). Current clinic and appointment details are intentionally unpublished. The gallery contains activity photos, professional credentials, training and honorary awards. Public certificate PDFs are flattened, cropped copies with personal identifiers removed. Master’s and bachelor’s degree certificates, raw CVs, personal phone/email and unredacted originals are not published. The Outstanding Graduate document is an honorary award, not a degree certificate.

The portrait and personal biography were supplied for this profile and are not reusable stock assets from the HTML5 UP template.

## Media maintenance

`tools/prepare_media.py` creates optimized images and public PDF derivatives from a separately stored private source directory. It preserves all originals and removes identifying numbers before rasterizing public PDF pages; do not copy the private source directory into this repository. The script needs Pillow and PyMuPDF. Gallery captions and links are maintained in both HTML files.
