# Complete beginner's installation guide

This guide assumes you can log in to WordPress but does not assume you have built a site before.

## 1. Prepare safely

Ask your hosting company how to make a full backup of both files and the database. Make one now.

If the site already receives visitors, create a staging copy and perform the installation there first. A staging site is a private copy used for testing. Most decent WordPress hosts provide one-click staging; naming no names, some less decent ones hide it behind support.

Confirm that WordPress is version 6.4 or later under **Dashboard → Updates**. Under **Tools → Site Health → Info → Server**, check that PHP is at least 7.4. PHP 8.1 or newer is recommended.

## 2. Install the Kadence parent theme

1. Download the repository's complete setup ZIP and unzip it on your computer.
2. In WordPress, open **Appearance → Themes**.
3. Select **Add New**, then **Upload Theme**.
4. Choose `kadence.1.5.1.zip` from the extracted `packages` folder.
5. Select **Install Now**.
6. When WordPress finishes, return to the Themes screen. You do not need to activate Kadence yet.

The parent theme supplies the underlying layout and components. Haven's child theme holds the changes.

## 3. Install and activate Haven

1. From **Appearance → Themes → Add New → Upload Theme**, select `haven-tabletop-kadence-0.5.0.zip`.
2. Choose **Install Now**.
3. Select **Activate**.
4. Confirm that the active theme is **Haven Tabletop Kadence**.

If WordPress reports that the parent theme is missing, install Kadence from step 2 and try again.

## 4. Install Starter Templates

1. Open **Plugins → Add New Plugin → Upload Plugin**.
2. Select `kadence-starter-templates.2.3.2.zip`.
3. Choose **Install Now**, then **Activate Plugin**.

Kadence Blocks is optional but useful. Install it from **Plugins → Add New Plugin**, search for “Kadence Blocks”, check the author, then install and activate it.

Do not import a complete demo over an existing live website without a backup. Full-site imports can add pages, menus, media and settings.

## 5. Set the identity

1. Open **Settings → General**.
2. Set the site title to **Haven Tabletop Events Calendar**.
3. Add a short tagline, for example **Find your next tabletop game**.
4. Save.
5. Open **Appearance → Customise → Site Identity**.
6. Upload the finished logo when it exists. Until then, the package includes a placeholder at `theme/haven-tabletop-kadence/assets/logo-placeholder.svg`.

Use the full wordmark in the header. Keep a square or simplified mark for the browser icon.

## 6. Create the main pages

Open **Pages → Add New** and create these pages:

| Page title | Recommended slug |
|---|---|
| Home | `home` |
| Find Games | `find-games` |
| Events | `events` |
| Venues | `venues` |
| Organisers | `organisers` |
| List Your Event | `list-event` |
| Shop | `shop` |
| Blog | `blog` |
| Contact | `contact` |
| Privacy Policy | `privacy-policy` |
| Terms | `terms` |

Publish each page. Content can be added gradually.

## 7. Build the homepage

1. Edit the **Home** page.
2. Open the block inserter and choose **Patterns**.
3. Look under **Haven Tabletop**.
4. Insert the Haven homepage pattern.
5. Replace placeholder text and links where necessary.
6. Publish or update the page.
7. Open **Settings → Reading**.
8. Set **Your homepage displays** to **A static page**.
9. Choose **Home** as the homepage and **Blog** as the posts page.
10. Save changes.

The child theme provides useful fallback output for `[tabletop_events_finder]`, `[tabletop_upcoming_events]` and `[tabletop_venues_grid]`. When the production events plugin is ready, connect or replace those shortcodes with its real search and listing components.

## 8. Create navigation

1. Open **Appearance → Menus**, or **Appearance → Editor → Navigation** on block-enabled installations.
2. Create a menu called **Primary**.
3. Add Home, Find Games, Events, Venues, Organisers, Shop and Blog.
4. Add **List Your Event** as the final action.
5. Assign the menu to Kadence's primary navigation location.
6. Save and test it on a phone.

Keep labels short. A navigation menu is not a filing cabinet.

## 9. Add the homepage sponsor

The sponsor area is not an advert slot and should not contain AdSense code.

1. Open **Appearance → Widgets**.
2. Find the **Homepage Sponsor** widget area.
3. Add a Custom HTML, Image or Group block.
4. Begin with the visible label **Supported by**.
5. Add the sponsor's logo, a short factual line and a normal link.
6. Save.

If there is no active sponsor, leave the widget area empty. The page will not display a blank panel.

## 10. Configure advertising

Before adding adverts, obtain AdSense approval, publish a privacy policy and configure a consent platform appropriate to the countries you serve.

1. Open **Appearance → Widgets**.
2. Add approved advert markup or an advert-manager shortcode to **Below Header Advert**.
3. Add the second unit to **In-content Advert**.
4. Save.

The child theme suppresses these placements on the front page, contact and legal pages, shop pages, and event-submission pages. In-content placement also requires enough paragraph content to avoid shoving an advert into a two-sentence notice.

Read [ADVERTISING-AND-SPONSORS.md](ADVERTISING-AND-SPONSORS.md) before changing these rules.

## 11. Configure permanent links

1. Open **Settings → Permalinks**.
2. Select **Post name**.
3. Save changes, even if it was already selected.

This refreshes WordPress routing and often fixes event or profile pages returning a 404 after a plugin change.

## 12. Check the site

Test the following while logged out:

- Homepage has no AdSense.
- Sponsor panel appears only when populated.
- Navigation works with keyboard and touch.
- Find Games, Events and Venues links open the expected pages.
- Blog, event and profile adverts do not overlap navigation.
- Contact, privacy, terms, shop and event-submission pages contain no automatic adverts.
- Text remains readable at 200% zoom.
- There is no horizontal scrolling on a 320-pixel-wide screen.

Clear any WordPress, hosting and CDN caches after changes.

## Common problems

### “The package could not be installed. The theme is missing the style.css stylesheet.”

You uploaded the complete setup ZIP as a theme. Extract it on your computer and upload only `haven-tabletop-kadence-0.5.0.zip`.

### “The parent theme is missing.”

Install `kadence.1.5.1.zip`, then activate the Haven child theme.

### Raw shortcode text appears

Confirm the Haven child theme is active. If a third-party plugin registers the same shortcode incorrectly, deactivate it temporarily and test again.

### The homepage pattern is not listed

Confirm the active theme version is 0.5.0, refresh the editor, and check the **Haven Tabletop** pattern category.

### Changes are not visible

Clear page cache, object cache, CDN cache and the browser cache. Test in a private browser window.

### The site is broken after an update

Restore the backup or staging snapshot, then follow [UPDATING.md](UPDATING.md). Do not repeatedly click Update and hope the fourth attempt develops judgement.

