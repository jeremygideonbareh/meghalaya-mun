# Meghalaya Model United Nations

Single-page cinematic site for [@meghalaya_mun](https://www.instagram.com/meghalaya_mun/), built around the 7th International Shillong Edition (theme: Renovar · Renasci · Renascentia).

## Content

Everything on the page is in `src/data/content.ts`, sourced from their Instagram and the official 24-page MMUN_26 brochure linked from their Linktree. Photos are cropped from that brochure (`source-photos/brochure/`) by `npm run images` (Python + Pillow).

The logo comes from the official artwork (`source-photos/logo/mmun-logo.png`). `python tools/trace_logo.py` traces it into `src/data/logo.json`, which gives the crown and lettering used by the header, the intro, the watermarks and the 3D crown.

## Motion

GSAP 3.15 with ScrollTrigger, ScrollSmoother, SplitText and DrawSVG, all in `src/lib/cinema.ts`. Sections opt in through `data-*` attributes. The title sequence is inline in `index.html` so it plays before any JavaScript loads. The site runs at full motion for everyone by default, on phones as well as desktops (ScrollSmoother glides touch scrolling too). A Motion toggle in the header lets anyone switch it off, and that choice is remembered.

## Type

Ranade by Indian Type Foundry (Fontshare, ITF Free Font License), with Geist and Geist Mono. The full Ranade faces live in `source-fonts/`; `python tools/subset_fonts.py` cuts them down to the Latin glyphs the page can show and writes what the site loads into `public/fonts/`.

## Develop

```bash
npm install
npm run dev
```

`npm run build` type-checks, builds and pre-renders `dist/index.html`. Pushing to `main` deploys to GitHub Pages.
