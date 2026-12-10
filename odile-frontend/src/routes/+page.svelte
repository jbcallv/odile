<script>
	import { config } from '$lib/config.js';
	import AppStoreButton from '$lib/components/AppStoreButton.svelte';
	import ArtistCard from '$lib/components/ArtistCard.svelte';
	import Hero from '$lib/components/Hero.svelte';
	import LooksCarousel from '$lib/components/LooksCarousel.svelte';
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';
	import PriceColumn from '$lib/components/PriceColumn.svelte';
	import QuoteBand from '$lib/components/QuoteBand.svelte';
	import ResultsSection from '$lib/components/ResultsSection.svelte';
	import SiteHeader from '$lib/components/SiteHeader.svelte';
	import StepCard from '$lib/components/StepCard.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { reveal } from '$lib/actions/reveal.js';
	import { heroSlides } from '$lib/heroSlides.js';
	import { siteLooks } from '$lib/looks.js';
	import { artists, quote } from '$lib/editorial.js';
</script>

<svelte:head><title>Odile · Your face, considered</title></svelte:head>

<SiteHeader />

<Hero slides={heroSlides} />

<section class="wrap section">
	<p class="statement reveal" use:reveal>Odile reads your face the way a makeup artist would, then tells you plainly <em>what suits you,</em> and why.</p>
</section>

<section id="how" class="wrap section three">
	<StepCard title="Three selfies" text="At home, by a window. About two minutes." photoName="capture-v3" photoAlt="Hands holding a phone by a sunlit window" />
	<StepCard title="An honest reading" text="Undertone, skin, face shape and features." photoName="reading-v3" photoAlt="Close-up of an eye and brow in soft light" offset={56} />
	<StepCard title="Looks that suit you" text="Shown on your own face, with real products." photoName="looks-v3" photoAlt="A hand holding a red lipstick on linen" offset={112} />
</section>

<section id="looks" class="wrap section">
	<LooksCarousel looks={siteLooks}>
		{#snippet heading()}
			<h2 class="reveal" use:reveal>Three looks, <em>made for your face.</em></h2>
		{/snippet}
	</LooksCarousel>
</section>

<section id="results" class="wrap section">
	<ResultsSection />
</section>

<section id="artists" class="wrap section two">
	<PhotoPlaceholder name="designed-v3" alt="Portrait with sheer skin, rose blush and a berry lip" />
	<div class="stack reveal" use:reveal>
		<h2>A look designed for you, <em>by hand.</em></h2>
		<p class="note">Keep the base sheer, let the lip do the work.</p>
	</div>
</section>

<section class="wrap section two">
	<div class="stack reveal" use:reveal>
		<h2>Our artists work <em>by hand.</em></h2>
		<p class="lead">Every designed look is made by a working makeup artist, for your face alone.</p>
	</div>
	<PhotoPlaceholder name="artistry-v2" alt="A makeup artist lining a model's lips" />
</section>

{#if artists.length}
	<section class="wrap section">
		<div class="artists-head"><span class="label">Our artists</span></div>
		<div class="three">
			{#each artists as artist (artist.name)}<ArtistCard {artist} />{/each}
		</div>
	</section>
{/if}

<section id="pricing" class="wrap section">
	<h2 class="reveal" use:reveal>From a boutique to a <em>private appointment.</em></h2>
	<div class="three prices">
		<div class="reveal" use:reveal={0}><PriceColumn photo="grid-07" title="Free" text="Your Face report and one look of your choice. Each extra look is $4.99." action="Begin" href="/app" /></div>
		<div class="reveal" use:reveal={120}><PriceColumn photo="night-out-2" title="Designed by our team · $149" text="A look designed by hand, on your own face." action="Have it designed" href="/app" /></div>
		<div class="reveal" use:reveal={240}><PriceColumn photo="grid-06" title="Private consultation · $399" text="45 minutes by video with your artist." action="Book" href="/app" /></div>
	</div>
</section>

{#if quote}<QuoteBand {quote} />{/if}

<section id="download" class="wrap section two">
	<div class="stack reveal" use:reveal>
		<h2>Begin with <em>three selfies.</em></h2>
		<p class="lead">Free to start. Your photos stay private.</p>
		<AppStoreButton />
		<span class="label">Opens the web app until the iPhone app launches</span>
	</div>
	<PhotoPlaceholder name="download-v2" alt="A young woman in a silk robe taking a selfie by a window" />
</section>

<footer class="wrap section footer">
	<Wordmark size={40} />
	<span class="footer-links label"><a href={config.instagramUrl} target="_blank" rel="noopener">Instagram</a><a href={`mailto:${config.contactEmail}`}>Contact</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a><span>© 2026 Odile</span></span>
</footer>

<style>
	.wrap {
		max-width: 1440px;
		margin: 0 auto;
		padding: 0 clamp(24px, 5vw, 80px);
	}
	.section {
		--pad: clamp(120px, 14vw, 220px);
		padding-top: var(--pad);
		scroll-margin-top: calc(136px - var(--pad));
	}
	.two > :global(.photo) {
		max-height: calc(100svh - 176px);
	}
	h2 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		letter-spacing: -0.02em;
	}
	h2 {
		font-size: clamp(44px, 5vw, 76px);
		line-height: 1.02;
	}
	.button {
		align-self: flex-start;
		height: 52px;
		padding: 0 32px;
		display: inline-flex;
		align-items: center;
		border: 1px solid var(--ink);
		text-decoration: none;
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		transition: background 0.4s var(--ease);
	}
	.button:hover {
		background: var(--paper-warm);
	}
	.statement {
		margin: 0 0 0 clamp(0px, 8vw, 160px);
		max-width: 1060px;
		font-family: var(--font-display);
		font-size: clamp(34px, 4.4vw, 64px);
		line-height: 1.12;
	}
	.three {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr));
		gap: clamp(24px, 3vw, 48px);
		align-items: start;
	}
	.two {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr));
		gap: clamp(48px, 6vw, 120px);
		align-items: center;
	}
	.stack {
		display: flex;
		flex-direction: column;
		gap: 32px;
	}
	.note {
		margin: 0;
		font-family: var(--font-hand);
		font-size: 40px;
		line-height: 1.15;
	}
	.lead {
		margin: 0;
		max-width: 380px;
		color: var(--ink-muted);
	}
	.prices {
		margin-top: 72px;
	}
	.footer-links {
		display: flex;
		flex-wrap: wrap;
		justify-content: flex-end;
		gap: 12px 20px;
	}
	.footer-links a {
		color: inherit;
		text-decoration: none;
	}
	.footer {
		display: flex;
		justify-content: space-between;
		align-items: flex-end;
		gap: 24px;
		padding-bottom: 48px;
	}
	.artists-head {
		margin-bottom: 48px;
	}
	.label {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
