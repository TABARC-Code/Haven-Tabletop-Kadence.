# Project description

## Short GitHub description

An update-safe Kadence child theme and starter package for Haven Tabletop Events Calendar, with mobile-first layouts, sponsor placement, controlled AdSense and beginner-friendly setup.

## The problem

Haven needs to serve several audiences without making any of them fight the interface. Players want a nearby game quickly. Organisers want seats filled. Venues want a useful profile. Editors need room for search-friendly articles, and the business needs sponsorship and advertising income.

A generic conference template gets part of the way there, but only part. It understands schedules and speakers; it does not understand a recurring local game scene, nor the difference between a sponsor relationship and an automated advert.

This repository turns Kadence into a practical foundation for that product.

## Product viewpoint

The homepage is a discovery surface, not an advertising inventory sheet. It leads with the proposition, a compact finder, upcoming events, audience-specific calls to action, venues, shop content, trust and frequently asked questions. An optional sponsor panel replaces front-page AdSense and remains explicitly labelled.

Blog posts, event records, venue profiles and organiser profiles can carry advertising. The layout reserves space to reduce visual movement, keeps adverts away from navigation, and avoids automatic insertion on short or sensitive pages. That will not magically make every Core Web Vital green; anyone claiming otherwise is usually selling something.

## Architecture

The implementation is a child theme of Kadence. Parent-theme files remain untouched, which protects Haven's work when Kadence is updated.

The child theme provides:

- design tokens through `theme.json` and CSS custom properties;
- WordPress Customizer and widget integration for sponsor and advert content;
- conditional placement logic in `functions.php`;
- a registered homepage block pattern;
- safe shortcode fallbacks for event discovery components;
- a replaceable SVG logo placeholder;
- accessibility-minded focus, contrast and reduced-motion treatment.

The future calendar or directory plugin should own event data, filtering, submissions and profile records. The theme owns presentation and placement. Keeping those responsibilities apart makes migration and testing less theatrical.

## Intended content types

| Content | Purpose | Typical primary action |
|---|---|---|
| Event | Date, game, capacity, organiser and venue | View or join |
| Venue | Address, facilities and hosted events | See events here |
| Organiser | Biography, systems and scheduled games | See organised events |
| Blog post | Guides, local discovery and editorial content | Continue reading |
| Shop product | Print-on-demand merchandise | Buy |

The child theme recognises common event, venue and organiser post-type slugs. Confirm and extend those identifiers when the production plugin is selected.

## Brand

Haven uses high-contrast editorial composition with restrained colour:

- Haven Ink: `#080808`
- Signal Red: `#EF2B12`
- Deep Red: `#A91E0D`
- Paper: `#F3F0E9`
- Clean White: `#FFFDF8`
- Studio Grey: `#A7A39C`

Display typography uses Space Grotesk; functional copy uses Inter. The detailed rules, tokens and examples are in the bundled brand guide.

## Release philosophy

Changes should be small, reviewable and reversible. Each release is checked for syntax, package integrity, documentation drift and obvious contradictions between product rules and code.

That is the Kaizen part: observe, correct, verify, record. It is less exciting than a heroic rewrite and considerably more useful.

## Suggested repository settings

- Visibility: public
- Default branch: `main`
- Topics: `wordpress`, `kadence`, `child-theme`, `events-calendar`, `tabletop-gaming`, `adsense`, `accessibility`
- Issues: enabled
- Discussions: optional
- Wiki: disabled; documentation belongs beside the code
- Releases: attach the child-theme and complete-setup ZIP files
