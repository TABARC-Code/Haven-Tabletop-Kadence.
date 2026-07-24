# Haven Tabletop Events Calendar — Kadence Foundation

An update-safe Kadence child theme and starter package for the Haven Tabletop Events Calendar.

The project gives a WordPress administrator a branded, mobile-first foundation for finding tabletop events, presenting venues and organisers, publishing useful editorial content, and earning sensible advertising revenue without turning the homepage into a digital billboard.

The homepage contains no automatic AdSense placements. It can show one clearly labelled sponsor block instead. Advertising is reserved for blog posts, event pages, and venue or organiser profiles, where it has context and room to breathe.

## Start here

If WordPress is new to you, do not begin by opening PHP files and hoping inspiration strikes. Read [INSTALL-ME-FIRST.md](INSTALL-ME-FIRST.md), then follow the detailed [beginner installation guide](docs/INSTALL-FOR-BEGINNERS.md).

The `packages` directory contains the files needed for installation:

1. `kadence.1.5.1.zip` — the required parent theme.
2. `kadence-starter-templates.2.3.2.zip` — Kadence's starter-template importer.
3. `haven-tabletop-kadence-0.5.0.zip` — the Haven child theme.
4. `haven-tabletop-complete-setup-0.5.0.zip` — all of the above, documentation included.

Do not unzip theme or plugin packages before uploading them to WordPress.

## What is included

- A Kadence child theme with Haven colours, typography, spacing and component styling.
- A placeholder logo that can be replaced without changing theme code.
- A native WordPress block pattern for the mobile-first homepage.
- Sponsor and advertising widget areas with conservative display rules.
- Fallback event-finder, upcoming-events and venue shortcodes, so unfinished calendar integration does not leave raw shortcode text on the page.
- A twelve-page branding guide PDF.
- Homepage, advertising and update maps.
- Automated checks for PHP syntax, JSON, package integrity and required release files.

## Design direction

The visual system takes its cue from the supplied Kontour Studios reference: oversized editorial typography, warm paper-like neutrals, disciplined black and a sharp signal red. It is an interpretation for Haven, not a cloned portfolio page.

The display face is **Space Grotesk** with **Inter** for interface and body copy. Both are loaded from Google Fonts by the child theme. If privacy policy or performance requirements forbid remote fonts, see [BRAND-GUIDE.md](docs/BRAND-GUIDE.md) for the fallback stack.

## Advertising model

| Page type | Below-header advert | In-content advert | Homepage sponsor |
|---|---:|---:|---:|
| Static homepage | No | No | Optional |
| Blog post | Yes | Yes, when content is long enough | No |
| Event page | Yes | Yes, when content is long enough | No |
| Venue profile | Yes | Yes, when content is long enough | No |
| Organiser profile | Yes | Yes, when content is long enough | No |
| Contact, legal, shop and event submission | No | No | No |

Ad code is entered through WordPress widgets. It is not hard-coded into templates, which makes changes safer and consent-management integration possible.

## Requirements

- WordPress 6.4 or later.
- PHP 7.4 or later; PHP 8.1+ is preferable.
- The free Kadence parent theme.
- Administrator access to WordPress.
- HTTPS on the live site.

Kadence Blocks is useful but optional. The child theme's core homepage pattern uses WordPress blocks and Kadence-compatible markup rather than requiring a premium builder.

## Repository map

```text
theme/haven-tabletop-kadence/  Installable child-theme source
packages/                       Ready-to-upload ZIP packages
docs/                           Brand, installation and implementation guides
tools/                          Reproducible documentation tooling
.github/workflows/              Automated release checks
```

## Development

Clone the repository, copy `theme/haven-tabletop-kadence` into `wp-content/themes`, and ensure the Kadence parent theme is installed alongside it.

Run the local validation script:

```bash
bash tools/validate-release.sh
```

Build a fresh child-theme package:

```bash
bash tools/package-theme.sh
```

The scripts use standard command-line tools. They deliberately avoid a fashionable dependency graph for tasks that amount to checking text files and making a ZIP.

## Updating

Update the Kadence parent theme through WordPress in the normal way. Haven customisations belong in the child theme and should survive parent updates. Back up first, use staging when possible, and read [UPDATING.md](docs/UPDATING.md).

## Status

Version `0.5.0` is a foundation release. Branding, homepage structure, sponsor placement and advertising rules are implemented. The event data layer is intentionally adapter-friendly: connect the eventual calendar plugin to the documented shortcodes or replace the fallbacks with native blocks.

See [DESCRIPTION.md](DESCRIPTION.md) for the technical rationale and [KAIZEN-AUDIT.md](docs/KAIZEN-AUDIT.md) for the current audit.

## Licence

The Haven child theme is licensed under GPL-2.0-or-later. Kadence and the Starter Templates plugin retain their own upstream licences and copyright notices.
