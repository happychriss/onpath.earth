# onpath.earth

Static English and German website for OnPath: **Deine Tour. Einfach. / Your route. Made simple.**

This repository is independent of the Android app at `happychriss/OnPath`.

## Build and preview

Python 3.10+ and Node.js (only for the JavaScript syntax check) are enough. There are no package dependencies.

```sh
python3 build.py
python3 scripts/check_site.py
node --check assets/app.js
python3 -m http.server 8000 --directory dist
```

Header and footer navigation are shared by all pages in `site_navigation.py`. Keep both languages aligned; project links place the idea and its technical implementation next to each other. The architecture article remains in English; links from German pages identify that language before the reader opens it.

English is at `/`, German at `/de/`. Every page has a corresponding language-switch destination and `hreflang` links. Font, photograph and scripts are served locally. No analytics or third-party embeds are included.

## Homepage and shared design

`home_de.html` and `home_en.html` contain the approved homepage. `home_page.py` loads them into the existing
bilingual builder. `assets/home-v2.css` is scoped to this homepage; `assets/editorial.css` extends the shared
article, help, access-page, header and footer styles. Secondary-page copy stays in `content_de.py`,
`content_en.py` and `legal_content.py`. Route URLs, language switches and review/noindex controls stay in the builder.

## Help pictures

App screens on the help pages: `help_shots.py` says which picture goes under which help section (DE and EN) with its
caption. Swap or add pictures: put the PNGs (phone screenshots, 1080 × 2400) in a folder, run
`python3 scripts/help_shots.py <folder> …` (writes `assets/help/*.webp` and `sizes.json`), then `python3 build.py`.
Current pictures: the Meran round captured on 7 November 2026 with app 0.17.3 and the browser planner, partly retaken after 0.18.0 (18 November 2026); „Standort teilen“ (O01–O06) from app 0.18.10. For 0.18.25 (28 December 2026) the planner pictures and D01, D05, D07, D11, D12, E01, E03, F02–F05, G02, K01, K02, M04, M05, N03, N04 were taken again; `assets/app/karte-einkehr.webp` is a crop of F04 (X01). For 0.18.26 (30 December 2026) all planner pictures in use and all phone pictures in use were taken again on the new map, German and English (OnPath `WebsitePicturesTool`, on an emulator); the marks of the test build were removed and the share link in O02 blurred. Older: `tourmenue` (E06, unused) and L01.
The pairing confirmation pictures are German app-test snapshots; where an English picture is unavailable, the
English page explicitly labels the German screen. Later source folders win.
Pictures can also sit inside a help text: `[[shots:name,name]]`. `ARTICLE_SHOTS` adds the same current pictures
to relevant hiking, cycling and outlook sections without editing their prose. All screenshots can be enlarged;
phone images retain their complete aspect ratio.

## Review and public launch

The build is a **review build** while `search_indexing_enabled` is false in `site-config.json`: `noindex` in HTML and HTTP headers, robots disallow crawling, and no sitemap. This does not make a deployment private: configure preview access separately in the hosting dashboard if needed. Use `python3 build.py --review` to force a review build even after launch. Cloudflare branch previews (`CF_PAGES_BRANCH` other than `main`) always force review mode.

Provider contact details and bilingual legal/privacy notices are included. See [legal sources and remaining hosting verification](docs/LEGAL-SOURCES.md). Before public launch, verify the actual hosting setup, processing and retention and update the notices as needed. Set `legal_review_complete` only after that review. The separate `search_indexing_enabled` switch is the owner's explicit launch decision; both were enabled for the owner-approved website launch on 13 December 2026. An indexing-enabled build refuses to run without legal completion.

After both are approved, the existing `python3 build.py` hosting command generates indexable pages, language-aware canonical/sharing metadata and a sitemap excluding error pages. An explicit release validation is also available:

```sh
python3 build.py --release
```

The release command refuses incomplete operator settings and unresolved legal draft markers. A completed form is not a substitute for reviewing the actual pages and data flows. Run `python3 scripts/check_release_modes.py` to test both modes and their safeguards in a disposable copy; it does not change the tracked configuration.

## Language on entry

English pages (`/`, `/try/`, `/help/…`, except `/under-the-hood/` and `/404/`) pass through `functions/_middleware.js`. A browser whose `Accept-Language` ranks German before English gets a 302 to the German twin (`Vary: Accept-Language, Cookie`). The DE/EN switch links carry `?lang=de|en`; the function stores that in the cookie `onpath_lang` (one year) and redirects to the clean address. A stored choice always wins; `/de/…` addresses are never redirected. `build.py` generates `lang_routes.js` (commit it) and `dist/_routes.json`, which limits the function to these pages. The privacy notice describes the cookie.

## Cloudflare Pages

The owner connects **this repository only** through the Cloudflare dashboard. No API token or account credentials belong here.

- Production branch: `main` (sessions push straight to it; pull requests only for workflows / deploy config, secrets and the legal pages – see `AGENTS.md`).
- Build command: `python3 build.py`; the reviewed configuration selects the mode.
- Output directory: `dist`.
- After legal completion and launch approval: enable `search_indexing_enabled`, keeping `legal_review_complete` true. The same build command then produces the release.
- The app repo, its builds and its releases are not involved.

No Cloudflare project, domain, DNS record or WordPress content is modified by this source change. Automatic deployment begins only after the owner connects the repository.

## Content and ownership

See [the five-point agent brief](docs/AGENT-BRIEF.md) and [release checklist](docs/RELEASE.md). `onpath.earth` is the canonical project website. Personal-background links use `https://44-2.de/` only; the owner plans to remove the old OnPath/OnPass pages there. Private marketing research, tentative numerical prices, tester lists, credentials and private Drive content must stay outside this public repository.

See [the original website colour palette](docs/COLORS.md) for the exact HEX codes and their uses.

See [asset notices](ASSET-NOTICES.md) for the photograph, font and logo sources. The original app artwork is used rather than a new logo interpretation.
