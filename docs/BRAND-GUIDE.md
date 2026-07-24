# Haven Tabletop Events Calendar

## Working brand guide · version 0.1

Haven Tabletop is a practical discovery service for people who want to play something face to face. The brand should feel like a sharp independent culture magazine crossed with a gig guide: confident, useful, nocturnal and local. It must never drift into faux-medieval parchment, neon gamer sludge or corporate conference beige.

The visual direction is informed by Pavel Lozovyi’s **KONTOUR STUDIOS — Website & Brand Identity** project. This is an interpretation for a different service, not a reproduction of its identity or assets.

## Brand proposition

**Name:** Haven Tabletop Events Calendar  
**Short name:** Haven Tabletop  
**Working line:** *Find your next table.*

The promise is simple: credible tabletop events, sorted clearly enough that people can decide where to go and what to play.

### Voice

- Direct, informed and welcoming.
- Geek-literate without assuming prior knowledge.
- Local detail beats empty excitement.
- Use “tabletop” as the umbrella term. Name board games, RPGs, card games and wargames when precision helps.
- Avoid “epic”, “ultimate”, “unleash”, “level up your experience” and other copy that smells faintly of an energy drink advert.

## Logo

The supplied SVG is deliberately a placeholder. It establishes the required footprint and contrast, not the final mark.

The final identity should contain:

1. A compact symbol that survives at 24 px, ideally based on a meeting point, table, pin or intersecting routes.
2. A horizontal wordmark for the website header.
3. A square avatar for favicons and social accounts.

Keep clear space equal to the height of the “H” around the full wordmark. Never place it over noisy photography without a solid dark holding shape.

## Colour system

| Token | Hex | Use |
|---|---:|---|
| Haven Ink | `#080808` | Main background, dark text on pale panels |
| Signal Red | `#EF2B12` | Primary CTA, active state, dates, editorial accents |
| Deep Red | `#A91E0D` | Hover/pressed state and restrained gradients |
| Paper | `#F3F0E9` | Main text and pale editorial panels |
| Clean White | `#FFFDF8` | Small high-contrast details only |
| Studio Grey | `#A7A39C` | Metadata, secondary information |
| Rule | `#2B2B2B` | Dividers, card borders and inactive controls |

Signal Red is punctuation, not wallpaper. Large red fields are allowed for campaign moments and featured listings, but most pages should stay dark with pale type. Never use grey for essential instructions or small body copy where contrast becomes marginal.

## Typography

### Primary recommendation

- **Display:** Space Grotesk, 500–700.
- **Body/UI:** Inter, 400–700.

Both are open fonts with broad language coverage. The combination carries the reference project’s large geometric headlines and clean interface copy without borrowing its proprietary treatment.

### Use

- Hero heading: fluid 52–144 px, line-height 0.92–1.0, tight tracking.
- Page heading: 44–80 px.
- Section heading: 32–56 px.
- Body: 17–20 px, line-height 1.5–1.65.
- Metadata: 12–14 px, uppercase only for short labels.

Do not set whole paragraphs in uppercase. Keep readable text lines near 60–72 characters.

## Layout language

- Wide 12-column desktop grid; 4 columns on mobile.
- Maximum wide content width: 1320 px.
- Strong horizontal rules and occasional numbered sections.
- Asymmetry is welcome, but event facts must remain predictable.
- Use generous black space. The site should breathe like a gallery wall, not behave like a supermarket leaflet.
- Corners are lightly rounded, 8–12 px. Pills are reserved for filters, tags and primary actions.

## Event UI

An event card should expose, in this order:

1. Date and start time.
2. Event title.
3. Game family and system.
4. Venue and approximate area.
5. Price, spaces and accessibility facts.
6. One clear action.

Colour alone must never indicate event type or availability. Pair colour with text and, where useful, an icon.

Suggested top-level filters:

- Roleplaying games
- Wargames
- Board games
- Trading and living card games
- Miniatures and hobby
- Social and beginner events

## Photography and graphics

Prefer close, directional images: hands moving pieces, measured terrain, character sheets in use, a venue filling before play. Grade towards deep black and warm red highlights, while preserving skin tone and game detail. Avoid generic dice-on-black stock photography unless the dice are genuinely part of the event.

Graphic devices include oversized cropped words, fine grid lines, date numerals, circular meeting-point marks and red light blooms. They should frame information rather than compete with it.

## Accessibility floor

- WCAG AA contrast for text and controls.
- Visible 3 px focus state.
- Minimum 44 × 44 px touch targets.
- No essential information hidden behind hover.
- Respect reduced-motion preferences.
- Use plain dates such as “Saturday 18 July, 6.30 pm”; do not rely on numeric-only dates.
- Every venue page should expose step-free access, accessible toilet, hearing/sensory notes and contact method as structured facts where known.

## WordPress implementation

Use the official Kadence theme as the parent and activate `haven-tabletop-kadence` as the child. Apply site-wide colours and type through the child `theme.json`; do not recreate them separately on every page.

The included **Events calendar homepage** block pattern supplies the launch page shell. Replace its temporary shortcode with the project’s Events Finder or Upcoming Events block once the plugin is active.

Kadence and Starter Templates remain third-party dependencies. Keep them updated through WordPress and never edit their distributed files directly.

## Advertising treatment

The homepage contains no AdSense. A single, directly managed sponsor block may sit below the complete header. It must be labelled “Supported by” and remain visually distinct from navigation and editorial listings.

The child theme supplies **Homepage sponsor**, **Below-header advertisement** and **Article, event and profile advertisement** widget areas. The sponsor area is separate from AdSense and accepts one logo, brief statement and link. Advert areas are clearly labelled “Advertisement” and contain no publisher ID or live advert script.

Rules for this site:

- No automated advertising on the homepage.
- One clearly disclosed homepage sponsor relationship at most.
- One header-adjacent advert on eligible content views, never a stack of banners.
- No in-page advertisement on the homepage.
- One in-content advertisement at most on individual articles, events and public profiles.
- No sticky header advert.
- No advert overlaying the mobile menu, filters or consent controls.
- Keep original page content visible in the first viewport, particularly on mobile.
- Do not load live adverts in local development or staging screenshots.
- Consent management must be settled before personalised advertising is enabled for UK and EEA visitors.
- Measure viewability and revenue alongside layout shift, bounce and event-search use. A placement earning slightly more while wrecking discovery is a false economy.
