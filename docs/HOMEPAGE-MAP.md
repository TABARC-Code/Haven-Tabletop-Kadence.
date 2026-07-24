# Haven Tabletop homepage map

## Production map · child theme 0.5.0

The homepage is deliberately mobile-first, but it does not put advertising inside the navigation stack. The main journey remains visible and usable before commercial extras begin nibbling at the page.

| Order | Section | WordPress structure | Data source at launch | Future plugin block | Primary action |
|---:|---|---|---|---|---|
| Header | Site header | Kadence Header Builder | Kadence | None | Menu/search |
| Sponsor | Below header | `kadence_after_header` widget area | Sponsor content | None | Sponsor link |
| 1 | Hero | Core Group, Heading, Buttons | Static pattern copy | None | `/find-games/` |
| 2 | Quick finder | Core Group + Shortcode | `[tabletop_events_finder compact="true"]` | `tabletop/events-finder` | Search |
| 3 | Upcoming events | Core Group + Shortcode | `[tabletop_upcoming_events limit="5" order="date-asc"]` | `tabletop/upcoming-events` | `/events/` |
| 4 | Players/organisers | Core Columns | Static pattern copy | None | Find/list |
| 5 | Venues | Core Group + Shortcode | `[tabletop_venues_grid limit="6"]` | `tabletop/venues-grid` | `/venues/` |
| 6 | Shop teaser | Core Group + Button | WooCommerce route | Product Collection later | `/shop/` |
| 7 | Trust statement | Core Group | Evidence-safe static copy | Metrics later | None |
| 8 | How it works | Core Details blocks | Static content | FAQ schema only if visible | Find/list |
| Footer | Site footer | Kadence Footer Builder | Kadence menus/widgets | None | Navigation/legal |

## Responsive behaviour

### Mobile, 0–767 px

- Single-column reading order.
- Hero CTA remains within the first content section.
- Players and organisers stack vertically.
- Finder begins compact; advanced controls belong behind an explicit reveal.
- Event and venue components use horizontal-free cards or lists. No sideways page scrolling.
- Advert containers accept a responsive unit up to 360 px wide. The in-page reservation is 250 px high only when that widget area is active.

### Tablet, 768–1023 px

- Keep event cards at two columns maximum.
- Players and organisers may remain two columns if the copy does not become narrow and ragged.
- Finder may reveal date and distance controls.

### Desktop, 1024 px and above

- Wide content limit: 1100–1320 px depending on section.
- Event and venue grids may use three columns.
- Finder may expose advanced filters without changing the basic field order.

## Plugin contract

The theme currently expects these shortcodes. They are compatibility seams, not a second permanent interface.

### Events finder

`[tabletop_events_finder compact="true"]`

Required output:

- Location input with an ordinary text-entry fallback.
- Game family select: roleplaying, wargames, board games, card games, miniatures/hobby, social/beginner or any.
- Search button.
- Proper `<label>` elements and useful validation messages.
- A form action or progressive enhancement that works without location permission.

Migration target: `tabletop/events-finder` with `compact: true`.

### Upcoming events

`[tabletop_upcoming_events limit="5" order="date-asc"]`

Required card data: date/time, title, game family/system, venue/online status, area, cost, spaces, access notes when known, organiser and one action.

Migration target: `tabletop/upcoming-events` with `limit: 5` and ascending start date.

### Venues grid

`[tabletop_venues_grid limit="6"]`

Required card data: name, area, venue type, supported game families, access summary and “See events here”.

Migration target: `tabletop/venues-grid` with `limit: 6`.

## Advertising map

Only active widget areas render. Empty slots produce no box or spacing.

The homepage has no AdSense positions. A separate **Homepage sponsor** block occupies the below-header position when populated. It is labelled “Supported by” and accepts a sponsor logo, short statement and ordinary link.

There are no automatic homepage adverts between the finder, events, venues, shop or FAQ. Do not add a top-row advert, secondary header advert or sticky mobile banner. Auto Ads must be checked so it does not create placements the theme deliberately removed.

Advertising is concentrated on substantive views instead:

| View | Below header | In content |
|---|---:|---:|
| Homepage | No | No |
| Blog index and archives | Yes, one | No |
| Blog article | Yes, one | Yes, after paragraph four |
| Event archive | Yes, one | No |
| Individual event | Yes, one | Yes, after paragraph four |
| Venue profile | Yes, one | Yes, after paragraph four |
| Organiser profile | Yes, one | Yes, after paragraph four |
| Shop, contact, legal and event-submission pages | No | No |

### Sponsor rules

- One sponsor at a time in the homepage block.
- Use a direct sponsor relationship, not automated advert code.
- Label the relationship visibly as “Supported by”.
- A sponsor logo must not exceed 260 px wide or 64 px high in the supplied layout.
- Link to the sponsor’s relevant landing page, with no misleading button text.
- Keep editorial listings and search results independent from sponsorship.
- If money, goods or services changed hands, record the agreement and follow applicable UK advertising-disclosure requirements.

## Footer map

| Column | Heading | Contents |
|---|---|---|
| 1 | About | Short purpose statement and operating area |
| 2 | Find | Find Games, Events, Venues, Shop |
| 3 | Organise | List an Event, For Shops, For Organisers, Advertise/Partner |
| 4 | Contact and legal | Contact, Privacy, Cookies, Terms, Accessibility |

On mobile the columns stack in that order. Legal and consent routes remain ordinary links, never hidden inside an accordion.

## Launch checks

- Confirm every route exists before publishing the pattern.
- Confirm the plugin shortcodes replace the theme's late-loading fallback cards.
- Do not publish invented testimonials or unsupported geographic claims.
- Verify one H1 only, logical heading order and visible keyboard focus.
- Test at 320, 360, 768, 1024 and 1440 px.
- Check layout shift with adverts both filled and unfilled.
- Validate visible FAQ copy before adding FAQ structured data.
