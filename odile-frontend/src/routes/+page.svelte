<script>
	import HeroSlideshow from '$lib/components/HeroSlideshow.svelte';
	import LooksCarousel from '$lib/components/LooksCarousel.svelte';
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';
	import PriceColumn from '$lib/components/PriceColumn.svelte';
	import SiteHeader from '$lib/components/SiteHeader.svelte';
	import StepCard from '$lib/components/StepCard.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { reveal } from '$lib/actions/reveal.js';
	import { heroSlides } from '$lib/heroSlides.js';
	import { siteLooks } from '$lib/looks.js';
</script>

<svelte:head><title>Odile · Your face, considered</title></svelte:head>

<SiteHeader />

<HeroSlideshow slides={heroSlides} />

<section class="wrap hero">
	<h1>
		<span class="rise" style:--delay="0.1s">Your face,</span>
		<em class="rise" style:--delay="0.3s">considered.</em>
	</h1>
	<div class="hero-side rise" style:--delay="0.6s">
		<p>Honest, expert advice about what suits your face.</p>
		<a class="button" href="/app">Begin</a>
	</div>
</section>

<section class="wrap section">
	<p class="statement reveal" use:reveal>Odile reads your face the way a makeup artist would, then tells you plainly <em>what suits you,</em> and why.</p>
</section>

<section id="how" class="wrap section three">
	<StepCard title="Three selfies" text="At home, by a window. About two minutes." photoName="capture" photoAlt="Hands holding a phone by a sunlit window" />
	<StepCard title="An honest reading" text="Undertone, skin, face shape and features." photoName="reading" photoAlt="Close-up of an eye and brow in soft light" offset={120} />
	<StepCard title="Looks that suit you" text="Shown on your own face, with real products." photoName="looks" photoAlt="A hand holding a red lipstick on linen" offset={240} />
</section>

<section id="looks" class="wrap section">
	<h2 class="reveal intro" use:reveal>Three looks, <em>made for your face.</em></h2>
	<LooksCarousel looks={siteLooks} />
</section>

<section id="artists" class="wrap section two">
	<PhotoPlaceholder name="designed" alt="Portrait with sheer skin, rose blush and a berry lip" />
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
	<PhotoPlaceholder name="artistry" alt="A makeup artist blending cream blush on a palette" />
</section>

<section id="pricing" class="wrap section">
	<h2 class="reveal" use:reveal>From a boutique to a <em>private appointment.</em></h2>
	<div class="three prices">
		<div class="reveal" use:reveal={0}><PriceColumn title="Free" text="Your Face report and recommended looks." action="Begin" href="/app" /></div>
		<div class="reveal" use:reveal={120}><PriceColumn title="Designed by our team · $59" text="A look designed by hand, on your own face." action="Have it designed" href="/app" /></div>
		<div class="reveal" use:reveal={240}><PriceColumn title="Private consultation · $149" text="45 minutes by video with your artist." action="Book" href="/app" /></div>
	</div>
</section>

<section id="download" class="wrap section two">
	<div class="stack reveal" use:reveal>
		<h2>Begin with <em>three selfies.</em></h2>
		<p class="lead">Free in your browser, or add Odile to your home screen. Your photos stay private.</p>
		<a class="button" href="/app">Begin</a>
	</div>
	<PhotoPlaceholder name="download" alt="Hands holding a phone in morning light" />
</section>

<footer class="wrap section footer">
	<Wordmark size={56} />
	<span class="small">© 2026 Odile</span>
</footer>

<style>
	.wrap {
		max-width: 1440px;
		margin: 0 auto;
		padding: 0 clamp(24px, 5vw, 80px);
	}
	.section {
		padding-top: clamp(120px, 14vw, 220px);
	}
	h1,
	h2 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		letter-spacing: -0.02em;
	}
	h1 {
		font-size: clamp(60px, 9vw, 140px);
		line-height: 0.94;
	}
	h1 span,
	h1 em {
		display: block;
	}
	h2 {
		font-size: clamp(44px, 5vw, 76px);
		line-height: 1.02;
	}
	.intro {
		max-width: 900px;
		margin-bottom: 72px;
	}
	.rise {
		animation: rise 1.4s var(--ease) var(--delay) both;
	}
	@keyframes rise {
		from {
			opacity: 0;
			transform: translate3d(0, 40px, 0);
		}
		to {
			opacity: 1;
			transform: none;
		}
	}
	.hero {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		align-items: flex-end;
		gap: 48px;
		padding-top: 72px;
	}
	.hero-side {
		display: flex;
		flex-direction: column;
		gap: 32px;
		max-width: 380px;
	}
	.hero-side p {
		margin: 0;
		font-size: 18px;
		color: var(--ink-muted);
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
	.footer {
		display: flex;
		justify-content: space-between;
		align-items: flex-end;
		padding-bottom: 48px;
	}
	.small {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
