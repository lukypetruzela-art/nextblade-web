# NextBlade brand on the website

**Source of truth:** the mobile app's `docs/NEXTBLADE_DESIGN_SYSTEM.md` (repo `nextblade-mobile`, R+ "Precision Editorial", checkpoint `aeb8351` on `feature/momentum-m11`) together with `src/theme/tokens.ts`, `src/core/share/tokens.ts` and `assets/brand/`. The website copies values from there; it never invents its own. When the app changes a brand value, update this file and `assets/styles.css` in the same commit.

No build-time dependency exists between the two repositories. Sync is manual and deliberate: compare this table with the app's design-system document at every app design checkpoint.

## Canonical values used by the web

| Token | Value | Web variable |
| --- | --- | --- |
| Teal (accent text and CTA, light) | `#0F766E` | `--teal` |
| Accent text on dark | `#5FC4B4` | `--teal-on-dark` |
| Mint (CTA on dark, growth line) | `#8EF2CC` | `--mint` |
| Forest (signature surface, Header 1) | `#0C3B35` | `--forest` |
| Forest deep (text on mint) | `#0B2C27` | `--forest-deep` |
| Ink (text light / background dark) | `#10201D` | `--ink` |
| Background light | `#F6F7F5` | `--bg` |
| Muted / tertiary (light) | `#4B5A56` / `#5C6B67` | `--muted` / `--tertiary` |
| Hairline / strong border (light) | `#D9DFDC` / `#7C8A86` | `--hairline` / `--border-strong` |
| Text / muted / hairline (dark) | `#F2F6F4` / `#A3B3AE` / `#2C403B` | `--d-text` / `--d-muted` / `--d-hairline` |

Share cards keep their own palettes (`src/core/share/tokens.ts`); the web shows them only as exported images.

## Type

Space Grotesk 500/600 (display, numerals, titles) and Inter 400/500/600 (body, labels), the same files the app ships (`@expo-google-fonts`, SIL OFL 1.1, licence in `assets/fonts/LICENSE-fonts.txt`). Self-hosted as Latin + Latin Extended subsets (Czech diacritics). Hierarchy mirrors the app: section label Inter 600 caps with tracking, titles Space Grotesk 600, one dominant numeral per view in Space Grotesk 500.

## Logo

Logo v1.0 "Signature Blade" (2026-12-04). Canonical master and generator live in the app repo: `assets/brand/source/nextblade-symbol.svg` and `scripts/brand/build_brand.py --web ../nextblade-web` (rules: app `docs/NEXTBLADE_BRAND_GUIDELINES.md`). Generated here: `assets/logo-symbol.svg` (header, footer, phone mock-ups, dark variant), `assets/icon.svg` + `favicon.ico` + `assets/favicon.png` (favicons), `assets/apple-touch-icon.png`, `assets/icon-192.png`, `assets/icon.png`, `assets/icon-maskable-512.png`, `site.webmanifest`. Wordmark = "NextBlade" in Space Grotesk 600 next to the symbol, unchanged. OG images: `python3 tools/build_og.py` (uses real app screenshots in `tools/og/`). Do not redraw, recolour or stretch.

## Signature elements

* Growth line: a thin mint curve rising to the right. Strong in the hero and final call to action only.
* Day calendar (Kalendář dní, formerly Momentum): 12 weeks × 7 days, scale none / 1 / 2 / 3 / 4+ (app `src/features/momentum/palette.ts`, web `--k0`…`--k4`), today as a ring, future as a dashed outline.
* Role chart (Pokrok "Výkony v čase"): stacked columns, primary surgeon `#0072B2` + assisting `#E69F00` (Okabe-Ito, app `chartPalette`), count above each column.
* Hairline rows and editorial labels instead of cards. No cards inside cards, gradients, glass, neon, heavy shadows or emoji icons.

## Terminology (cs / en, from the app locales)

Dnes / Today · Deník / Logbook · Playbook · Pokrok / Progress · Zapsat výkon / Log case · Uložit výkon / Save case · Hlavní operatér / Primary surgeon · Asistent / Assistant · Kontroly výsledků / Outcome checks · Příprava / Prepare · Uzavřít den / Close the day · Váš přehled / Your overview · Další milník / Next milestone · Na dosah / Within reach · Kalendář dní / Day calendar · Nahrát výkony z tabulky / Import cases from a table · Milníky / Milestones · Chirurgická cesta / Surgical Journey. Motto always in English: "Every case, a little better."

## Honesty rules for marketing

Every app screen on the site is labelled as an R+ design proposal or real export, with sample data. Each feature states whether it is in the beta or in preparation. Never present case counts as quality or competence, never show fake users, reviews, partners or certifications.

## Editing the site

Text and markup live in `tools/build_site.py` (both languages side by side). Run `python3 tools/build_site.py` and commit the generated `index.html` and `cs/index.html`. GitHub Pages serves the files as they are; there is no server-side build.
