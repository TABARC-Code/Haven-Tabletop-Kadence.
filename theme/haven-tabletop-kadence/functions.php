<?php
/**
 * Haven Tabletop child-theme setup.
 *
 * Keep behavioural changes here and presentation in style.css. Kadence remains
 * untouched so its updater can do its job without eating our homework.
 *
 * @package Haven_Tabletop
 */

defined( 'ABSPATH' ) || exit;

/**
 * Load the parent and child stylesheets in a predictable order.
 */
function haven_tabletop_enqueue_styles() {
	$theme = wp_get_theme();

	wp_enqueue_style(
		'haven-tabletop',
		get_stylesheet_uri(),
		array( 'kadence-global' ),
		$theme->get( 'Version' )
	);
}
add_action( 'wp_enqueue_scripts', 'haven_tabletop_enqueue_styles', 20 );

/**
 * Register one deliberately boring advert area below the complete header.
 *
 * An ad plugin, Custom HTML block or shortcode widget can supply the advert.
 * The theme owns placement and space reservation, but never stores publisher
 * IDs or live advert JavaScript.
 */
function haven_tabletop_register_advert_area() {
	$areas = array(
		'haven-home-sponsor' => array(
			'name'        => __( 'Homepage sponsor', 'haven-tabletop' ),
			'description' => __( 'A sponsor logo, short statement and link displayed below the header on the homepage. This is sponsorship, not an AdSense slot.', 'haven-tabletop' ),
		),
		'haven-below-header-ad' => array(
			'name'        => __( 'Below-header advertisement', 'haven-tabletop' ),
			'description' => __( 'One responsive advertisement for blog, event and public-profile views. It never appears on the homepage.', 'haven-tabletop' ),
		),
		'haven-single-content-ad' => array(
			'name'        => __( 'Article, event and profile advertisement', 'haven-tabletop' ),
			'description' => __( 'One responsive advertisement inserted into individual blog posts, events, venues and organiser profiles.', 'haven-tabletop' ),
		),
	);

	foreach ( $areas as $id => $area ) {
		register_sidebar(
			array(
				'name'          => $area['name'],
				'id'            => $id,
				'description'   => $area['description'],
				'before_widget' => '<div id="%1$s" class="haven-placement-widget %2$s">',
				'after_widget'  => '</div>',
				'before_title'  => '<h2 class="screen-reader-text">',
				'after_title'   => '</h2>',
			)
		);
	}
}
add_action( 'widgets_init', 'haven_tabletop_register_advert_area' );

/**
 * Decide whether the header advert should appear on the current request.
 *
 * Developers can disable it for particular templates using the
 * haven_tabletop_show_header_ad filter. Feeds, previews, 404 pages and search
 * results are excluded by default because they are poor landing surfaces.
 *
 * @return bool
 */
function haven_tabletop_should_show_header_ad() {
	$show = ! is_admin()
		&& ! is_feed()
		&& ! is_preview()
		&& ! is_404()
		&& ! is_search()
		&& ! is_front_page()
		&& haven_tabletop_is_ad_supported_view()
		&& is_active_sidebar( 'haven-below-header-ad' );

	return (bool) apply_filters( 'haven_tabletop_show_header_ad', $show );
}

/**
 * Render the stable, clearly labelled advert slot after Kadence's header.
 */
function haven_tabletop_render_header_ad() {
	if ( ! haven_tabletop_should_show_header_ad() ) {
		return;
	}
	?>
	<aside class="haven-header-ad" aria-label="<?php esc_attr_e( 'Advertisement', 'haven-tabletop' ); ?>">
		<span class="haven-header-ad__label" aria-hidden="true"><?php esc_html_e( 'Advertisement', 'haven-tabletop' ); ?></span>
		<div class="haven-header-ad__inner">
			<?php dynamic_sidebar( 'haven-below-header-ad' ); ?>
		</div>
	</aside>
	<?php
}
add_action( 'kadence_after_header', 'haven_tabletop_render_header_ad', 20 );

/**
 * Render the homepage sponsor in the position used by header adverts elsewhere.
 *
 * The widget area is intentionally separate from AdSense. Sponsorship needs a
 * human agreement, a stable destination and clear labelling rather than an
 * automated creative wandering in from the network.
 */
function haven_tabletop_render_home_sponsor() {
	if ( ! is_front_page() || ! is_active_sidebar( 'haven-home-sponsor' ) ) {
		return;
	}
	?>
	<aside class="haven-home-sponsor" aria-label="<?php esc_attr_e( 'Homepage sponsor', 'haven-tabletop' ); ?>">
		<div class="haven-home-sponsor__inner">
			<span class="haven-home-sponsor__label"><?php esc_html_e( 'Supported by', 'haven-tabletop' ); ?></span>
			<div class="haven-home-sponsor__content">
				<?php dynamic_sidebar( 'haven-home-sponsor' ); ?>
			</div>
		</div>
	</aside>
	<?php
}
add_action( 'kadence_after_header', 'haven_tabletop_render_home_sponsor', 20 );

/**
 * Return the content types that support advertising.
 *
 * The filter allows the events plugin to amend slugs without editing this
 * theme. These defaults cover the project's planned post types plus The Events
 * Calendar's established event type.
 *
 * @return array<int, string>
 */
function haven_tabletop_ad_supported_post_types() {
	$post_types = array( 'post', 'tbg_event', 'tbg_venue', 'tbg_organiser', 'tribe_events' );

	return array_values( array_unique( array_map( 'sanitize_key', (array) apply_filters( 'haven_tabletop_ad_supported_post_types', $post_types ) ) ) );
}

/**
 * Decide whether the current view belongs to the restrained advert map.
 *
 * @return bool
 */
function haven_tabletop_is_ad_supported_view() {
	$post_types     = haven_tabletop_ad_supported_post_types();
	$blog_view      = is_home() || is_category() || is_tag() || is_date() || is_author();
	$event_archives = (array) apply_filters( 'haven_tabletop_ad_supported_archives', array( 'tbg_event', 'tribe_events' ) );

	return $blog_view
		|| is_singular( $post_types )
		|| is_post_type_archive( array_map( 'sanitize_key', $event_archives ) );
}

/**
 * Capture the reusable in-content advert markup.
 *
 * @return string
 */
function haven_tabletop_get_content_ad() {
	if ( ! is_active_sidebar( 'haven-single-content-ad' ) ) {
		return '';
	}

	ob_start();
	?>
	<aside class="haven-content-ad" aria-label="<?php esc_attr_e( 'Advertisement', 'haven-tabletop' ); ?>">
		<span class="haven-content-ad__label" aria-hidden="true"><?php esc_html_e( 'Advertisement', 'haven-tabletop' ); ?></span>
		<div class="haven-content-ad__inner">
			<?php dynamic_sidebar( 'haven-single-content-ad' ); ?>
		</div>
	</aside>
	<?php
	return (string) ob_get_clean();
}

/**
 * Insert an advert after a numbered closing paragraph.
 *
 * Content shorter than the requested position is left alone. It already has
 * the eligible below-header placement, and squeezing another advert into a
 * thin profile would be clumsy.
 *
 * @param string $content Rendered post content.
 * @param string $advert  Advert markup.
 * @param int    $after   Paragraph number.
 * @return string
 */
function haven_tabletop_insert_after_paragraph( $content, $advert, $after = 4 ) {
	$closing = '</p>';
	$parts   = explode( $closing, $content );

	if ( count( $parts ) <= $after ) {
		return $content;
	}

	$output = '';
	foreach ( $parts as $index => $part ) {
		$output .= $part;
		if ( $index < count( $parts ) - 1 ) {
			$output .= $closing;
		}
		if ( $index + 1 === $after ) {
			$output .= $advert;
		}
	}

	return $output;
}

/**
 * Add one in-content advert to blog posts, events and public profiles.
 *
 * @param string $content Rendered post content.
 * @return string
 */
function haven_tabletop_add_single_content_ad( $content ) {
	if ( ! is_singular( haven_tabletop_ad_supported_post_types() )
		|| is_front_page()
		|| ! in_the_loop()
		|| ! is_main_query()
		|| post_password_required()
	) {
		return $content;
	}

	$advert = haven_tabletop_get_content_ad();
	if ( '' === $advert ) {
		return $content;
	}

	$plain_text = trim( wp_strip_all_tags( strip_shortcodes( $content ) ) );
	$words      = preg_split( '/\s+/u', $plain_text, -1, PREG_SPLIT_NO_EMPTY );
	$word_count = is_array( $words ) ? count( $words ) : 0;
	$minimum    = max( 0, (int) apply_filters( 'haven_tabletop_content_ad_min_words', 250, get_post_type() ) );

	if ( $word_count < $minimum ) {
		return $content;
	}

	$paragraph = (int) apply_filters( 'haven_tabletop_content_ad_after_paragraph', 4, get_post_type() );
	return haven_tabletop_insert_after_paragraph( $content, $advert, max( 1, $paragraph ) );
}
add_filter( 'the_content', 'haven_tabletop_add_single_content_ad', 20 );

/**
 * Provide deliberate fallbacks until the events plugin owns its shortcodes.
 *
 * These are registered late so a plugin implementation always wins. Without
 * them, WordPress would print the raw shortcode on a fresh installation,
 * which is technically honest but aesthetically rather grim.
 */
function haven_tabletop_register_shortcode_fallbacks() {
	$fallbacks = array(
		'tabletop_events_finder'   => 'haven_tabletop_finder_fallback',
		'tabletop_upcoming_events' => 'haven_tabletop_events_fallback',
		'tabletop_venues_grid'     => 'haven_tabletop_venues_fallback',
	);

	foreach ( $fallbacks as $shortcode => $callback ) {
		if ( ! shortcode_exists( $shortcode ) ) {
			add_shortcode( $shortcode, $callback );
		}
	}
}
add_action( 'init', 'haven_tabletop_register_shortcode_fallbacks', 99 );

/**
 * Render the finder fallback.
 *
 * @return string
 */
function haven_tabletop_finder_fallback() {
	return '<div class="haven-component-fallback"><p>' .
		esc_html__( 'The quick finder is being connected. The full search page is ready to use.', 'haven-tabletop' ) .
		'</p><a class="haven-fallback-link" href="' . esc_url( home_url( '/find-games/' ) ) . '">' .
		esc_html__( 'Open game search', 'haven-tabletop' ) .
		'</a></div>';
}

/**
 * Render the upcoming-events fallback.
 *
 * @return string
 */
function haven_tabletop_events_fallback() {
	return '<div class="haven-component-fallback"><p>' .
		esc_html__( 'Live event cards will appear here when the calendar plugin is active.', 'haven-tabletop' ) .
		'</p><a class="haven-fallback-link" href="' . esc_url( home_url( '/events/' ) ) . '">' .
		esc_html__( 'Browse events', 'haven-tabletop' ) .
		'</a></div>';
}

/**
 * Render the venue-grid fallback.
 *
 * @return string
 */
function haven_tabletop_venues_fallback() {
	return '<div class="haven-component-fallback"><p>' .
		esc_html__( 'Venue profiles are being connected to the directory.', 'haven-tabletop' ) .
		'</p><a class="haven-fallback-link" href="' . esc_url( home_url( '/venues/' ) ) . '">' .
		esc_html__( 'Browse venues', 'haven-tabletop' ) .
		'</a></div>';
}

/**
 * Register the homepage pattern shipped with this theme.
 */
function haven_tabletop_register_patterns() {
	if ( ! function_exists( 'register_block_pattern' ) ) {
		return;
	}

	register_block_pattern_category(
		'haven-tabletop',
		array( 'label' => __( 'Haven Tabletop', 'haven-tabletop' ) )
	);

	register_block_pattern(
		'haven-tabletop/events-homepage',
		array(
			'title'       => __( 'Events calendar homepage', 'haven-tabletop' ),
			'description' => __( 'A high-contrast homepage shell for tabletop event discovery.', 'haven-tabletop' ),
			'categories'  => array( 'haven-tabletop', 'featured' ),
			'content'     => haven_tabletop_homepage_pattern(),
		)
	);
}
add_action( 'init', 'haven_tabletop_register_patterns' );

/**
 * Return block markup separately so it can be tested and replaced later.
 *
 * @return string
 */
function haven_tabletop_homepage_pattern() {
	return <<<'HTML'
<!-- wp:group {"align":"full","className":"haven-hero haven-section","layout":{"type":"constrained"}} -->
<div class="wp-block-group alignfull haven-hero haven-section"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">Tabletop events · Nottingham and beyond</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":1,"className":"haven-display"} --><h1 class="wp-block-heading haven-display">Gather your party. Find your next game.</h1><!-- /wp:heading -->
<!-- wp:paragraph {"className":"haven-section__intro"} --><p class="haven-section__intro">From one-shot epics to ongoing campaigns, discover tabletop games happening near you, or online, this week.</p><!-- /wp:paragraph -->
<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {"className":"haven-button"} --><div class="wp-block-button haven-button"><a class="wp-block-button__link wp-element-button" href="/find-games/">Find games</a></div><!-- /wp:button --></div><!-- /wp:buttons -->
<!-- wp:paragraph {"fontSize":"small"} --><p class="has-small-font-size">Run game nights? <a href="/list-event/">List your event</a>.</p><!-- /wp:paragraph --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section haven-section--rule","layout":{"type":"constrained","contentSize":"800px"}} -->
<div class="wp-block-group alignfull haven-section haven-section--rule"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">Quick finder</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">Tell us where and what you play.</h2><!-- /wp:heading -->
<!-- wp:paragraph --><p>We’ll show you what’s on, without making you excavate six different social feeds.</p><!-- /wp:paragraph -->
<!-- wp:group {"className":"haven-finder-shell","layout":{"type":"constrained"}} --><div class="wp-block-group haven-finder-shell"><!-- wp:shortcode -->[tabletop_events_finder compact="true"]<!-- /wp:shortcode --></div><!-- /wp:group --></div><!-- /wp:group -->

<!-- wp:group {"anchor":"events","align":"full","className":"haven-section","layout":{"type":"constrained","wideSize":"1100px"}} -->
<div id="events" class="wp-block-group alignfull haven-section"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">What’s on</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">This week’s adventures.</h2><!-- /wp:heading -->
<!-- wp:paragraph {"className":"haven-section__intro"} --><p class="haven-section__intro">Real games, real tables. Here’s what’s coming up near you.</p><!-- /wp:paragraph -->
<!-- wp:shortcode -->[tabletop_upcoming_events limit="5" order="date-asc"]<!-- /wp:shortcode -->
<!-- wp:paragraph {"className":"haven-text-link"} --><p class="haven-text-link"><a href="/events/">See all events</a></p><!-- /wp:paragraph --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section haven-section--paper","layout":{"type":"constrained","wideSize":"1100px"}} -->
<div class="wp-block-group alignfull haven-section haven-section--paper"><!-- wp:columns {"style":{"spacing":{"blockGap":{"left":"2rem"}}}} --><div class="wp-block-columns"><!-- wp:column --><div class="wp-block-column"><!-- wp:group {"className":"haven-audience-card","layout":{"type":"constrained"}} --><div class="wp-block-group haven-audience-card"><!-- wp:paragraph {"className":"haven-index-number"} --><p class="haven-index-number">01</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">Looking to play?</h3><!-- /wp:heading -->
<!-- wp:paragraph --><p>Jump into local games, one-shots, leagues and ongoing campaigns. Filter by system, experience level and date, then sign up and play.</p><!-- /wp:paragraph -->
<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {"className":"haven-button"} --><div class="wp-block-button haven-button"><a class="wp-block-button__link wp-element-button" href="/find-games/">Find games</a></div><!-- /wp:button --></div><!-- /wp:buttons --></div><!-- /wp:group --></div><!-- /wp:column -->
<!-- wp:column --><div class="wp-block-column"><!-- wp:group {"className":"haven-audience-card","layout":{"type":"constrained"}} --><div class="wp-block-group haven-audience-card"><!-- wp:paragraph {"className":"haven-index-number"} --><p class="haven-index-number">02</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">Run game nights?</h3><!-- /wp:heading -->
<!-- wp:paragraph --><p>List events, fill seats and build a regular crowd. Made for game shops, cafés, pubs, clubs and independent GMs who want players through the door.</p><!-- /wp:paragraph -->
<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {"className":"haven-button"} --><div class="wp-block-button haven-button"><a class="wp-block-button__link wp-element-button" href="/list-event/">List your event</a></div><!-- /wp:button --></div><!-- /wp:buttons --></div><!-- /wp:group --></div><!-- /wp:column --></div><!-- /wp:columns --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section","layout":{"type":"constrained","wideSize":"1100px"}} -->
<div class="wp-block-group alignfull haven-section"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">Places to play</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">Local game shops and venues.</h2><!-- /wp:heading -->
<!-- wp:paragraph {"className":"haven-section__intro"} --><p class="haven-section__intro">Meet the spaces keeping the dice rolling, from dedicated game shops to pubs, cafés and community rooms.</p><!-- /wp:paragraph -->
<!-- wp:shortcode -->[tabletop_venues_grid limit="6"]<!-- /wp:shortcode -->
<!-- wp:paragraph {"className":"haven-text-link"} --><p class="haven-text-link"><a href="/venues/">Browse all venues</a></p><!-- /wp:paragraph --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section haven-section--red","layout":{"type":"constrained","contentSize":"850px"}} -->
<div class="wp-block-group alignfull haven-section haven-section--red"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">Haven goods</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">Gear up for the table.</h2><!-- /wp:heading -->
<!-- wp:paragraph {"className":"haven-section__intro"} --><p class="haven-section__intro">T-shirts, dice bags, GM screens and useful oddments for anyone who has rolled a natural one at precisely the wrong moment.</p><!-- /wp:paragraph -->
<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {"className":"haven-button is-style-outline"} --><div class="wp-block-button haven-button is-style-outline"><a class="wp-block-button__link wp-element-button" href="/shop/">Visit the shop</a></div><!-- /wp:button --></div><!-- /wp:buttons --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section","layout":{"type":"constrained","contentSize":"850px"}} -->
<div class="wp-block-group alignfull haven-section"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">Built on real listings</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">Useful to players. Useful to shops.</h2><!-- /wp:heading -->
<!-- wp:paragraph {"className":"haven-section__intro"} --><p class="haven-section__intro">Haven Tabletop helps players find games and gives independent organisers somewhere clear to publish them. No invented testimonials until real people have actually used the thing.</p><!-- /wp:paragraph --></div><!-- /wp:group -->

<!-- wp:group {"align":"full","className":"haven-section haven-section--paper haven-faq","layout":{"type":"constrained","contentSize":"850px"}} -->
<div class="wp-block-group alignfull haven-section haven-section--paper haven-faq"><!-- wp:paragraph {"className":"haven-kicker"} --><p class="haven-kicker">The practical bit</p><!-- /wp:paragraph -->
<!-- wp:heading {"level":2} --><h2 class="wp-block-heading">How it works.</h2><!-- /wp:heading -->
<!-- wp:details --><details class="wp-block-details"><summary>How do I find games?</summary><p>Choose your location and game type in the finder. You’ll see nearby events and online games with dates, systems and sign-up details.</p></details><!-- /wp:details -->
<!-- wp:details --><details class="wp-block-details"><summary>How do I list an event?</summary><p>Choose “List your event”, then add what you’re running, where and when. Capacity, experience level, accessibility and table expectations help players decide whether it suits them.</p></details><!-- /wp:details -->
<!-- wp:details --><details class="wp-block-details"><summary>Is it free to use?</summary><p>Players can browse listings without charge. The launch plan also keeps ordinary event listings free for organisers; any later paid promotion must be labelled clearly.</p></details><!-- /wp:details -->
<!-- wp:details --><details class="wp-block-details"><summary>Who runs these events?</summary><p>Independent GMs, clubs, community groups, game shops, cafés and pubs. Each listing should identify its organiser and provide a clear contact or booking route.</p></details><!-- /wp:details --></div><!-- /wp:group -->
HTML;
}
