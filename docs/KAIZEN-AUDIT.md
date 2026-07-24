# Haven Tabletop child theme

## Kaizen audit - version 0.5.0

### Outcome

The child theme has been reviewed across loading order, WordPress lifecycle use, placement conditions, content fallbacks, accessibility, escaping, layout stability, documentation and archive packaging.

The code is suitable for staging installation. It is not yet evidence of production compatibility with the separate events plugin because that plugin and a working WordPress database are not present in this build workspace.

## Corrections made

### 1. Removed a redundant parent stylesheet request

Kadence already enqueues its actual global stylesheet as `kadence-global`. The child theme previously requested the parent `style.css`, which contains theme metadata rather than the operational Kadence CSS.

The child stylesheet now:

- loads at priority 20;
- depends on `kadence-global`;
- uses the child theme version for cache invalidation.

### 2. Prevented adverts on short content

The previous helper claimed short pages would receive no in-content advert but appended one after the content. The implementation and comment contradicted each other.

The corrected rule requires:

- an eligible singular post type;
- the main query and main loop;
- no password protection;
- an active advert widget;
- at least 250 words;
- at least four completed paragraphs.

If those conditions are not met, only the eligible below-header placement remains.

### 3. Guaranteed no homepage AdSense

The header-advert condition now explicitly rejects `is_front_page()`. This remains correct even when WordPress is configured to display latest posts on the front page.

The homepage uses the separate `haven-home-sponsor` widget area instead.

### 4. Replaced raw-shortcode failure

A clean WordPress installation would otherwise display unresolved strings such as `[tabletop_events_finder]` until the events plugin was activated.

The theme now registers three fallback shortcodes at `init` priority 99, but only when the plugin has not already registered them:

- `tabletop_events_finder`
- `tabletop_upcoming_events`
- `tabletop_venues_grid`

Each fallback presents a concise status message and a working internal route. Plugin implementations win automatically.

### 5. Separated sponsorship from advertising

The homepage sponsor:

- uses its own widget area;
- appears only on the front page;
- is labelled `Supported by`;
- does not accept or imply automated AdSense behaviour;
- has constrained logo dimensions;
- remains separate from rankings, event cards and navigation.

### 6. Preserved update safety

All Haven changes remain inside the child theme. Kadence 1.5.1 and Starter Templates 2.3.2 remain untouched vendor packages.

## Security and output review

- Direct file execution is blocked with `defined( 'ABSPATH' ) || exit`.
- URLs created by fallback functions use `home_url()` and `esc_url()`.
- User-facing fallback text is escaped and translation-ready.
- Widget content is rendered through WordPress's registered sidebar system.
- No publisher ID, API key or sponsor destination is hard-coded.
- Filters use sanitised post-type and archive slugs.
- Password-protected content never receives an injected in-content advert.

## Accessibility review

- Sponsor and advert regions have accessible labels.
- Visible commercial labels remain ordinary text.
- Focus styling is visible and consistent.
- Reduced-motion preferences are respected.
- Sponsor logos are dimension-constrained without forced stretching.
- Fallback states contain links and do not depend on JavaScript.
- Homepage headings retain a single H1 and logical hierarchy.

## Performance review

- Redundant parent `style.css` loading has been removed.
- No JavaScript was added.
- Empty widget areas generate no placeholder space.
- Advert dimensions are reserved only when an advert area renders.
- The sponsor block is server-rendered and requires no external library.

## Remaining staging tests

1. Activate the child theme against Kadence 1.5.1.
2. Insert the homepage pattern into a clean page.
3. Confirm the final event plugin registers all three expected shortcodes.
4. Test sponsor content with text-only, logo-only and logo-plus-text widgets.
5. Verify AdSense creative sizes at 320, 360, 768, 1024 and 1440 px.
6. Check article injection with Classic Editor content and rendered block content.
7. Confirm final custom post-type slugs and archive behaviour.
8. Test consent management for UK and EEA visitors.
9. Run Lighthouse and WebPageTest with adverts blocked, delayed and filled.
10. Recheck Google publisher policies immediately before launch.

## Known dependency risk

The theme currently anticipates `tbg_event`, `tbg_venue`, `tbg_organiser` and `tribe_events`. If the project plugin uses different slugs, update them through `haven_tabletop_ad_supported_post_types` and `haven_tabletop_ad_supported_archives`; do not edit the core placement functions.

## Completed build validation

- PHP parsed successfully with an independent PHP parser.
- CSS parsed successfully with CSS Tree.
- `theme.json` parsed successfully.
- Homepage block comments balance at 58 opening and 58 closing markers.
- The brand PDF contains 12 populated A4 pages.
- All 12 PDF pages rendered to PNG without a Poppler error.
- The final PDF contact sheet was visually inspected for clipping, overlaps, broken glyphs and inconsistent page furniture.
- The child-theme and aggregate ZIP files were checked with `unzip -t`.
