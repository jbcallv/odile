<script>
	import { onMount } from 'svelte';
	import HeroCaption from '$lib/components/HeroCaption.svelte';
	import HeroSlideshow from '$lib/components/HeroSlideshow.svelte';
	import { nextIndex, startRotation } from '$lib/actions/rotation.js';

	let { slides, duration = 8000 } = $props();

	let active = $state(-1);
	let stopRotation = () => {};

	function rotate() {
		stopRotation();
		stopRotation = startRotation(slides.length, duration, () => (active = nextIndex(active, slides.length)));
	}

	function pick(index) {
		active = index;
		rotate();
	}

	onMount(() => {
		requestAnimationFrame(() => (active = 0));
		rotate();
		return () => stopRotation();
	});
</script>

<section class="hero">
	<div class="copy">
		<h1>
			<span class="rise" style:--delay="0.1s">Your face,</span>
			<em class="rise" style:--delay="0.3s">considered.</em>
		</h1>
		<div class="side rise" style:--delay="0.6s">
			<p>Honest, expert advice about what suits your face, shown on you.</p>
			<a class="button" href="/app">Begin</a>
		</div>
		<div class="rise" style:--delay="0.9s">
			<HeroCaption slide={slides[Math.max(active, 0)]} index={Math.max(active, 0)} count={slides.length} {duration} onPick={pick} />
		</div>
	</div>
	<div class="frame rise" style:--delay="0.2s">
		<HeroSlideshow {slides} {active} {duration} />
	</div>
</section>

<style>
	.hero {
		max-width: 1440px;
		margin: 0 auto;
		padding: 24px clamp(24px, 5vw, 80px) 0;
		display: grid;
		grid-template-columns: minmax(0, 5fr) minmax(0, 6fr);
		gap: clamp(40px, 6vw, 112px);
		align-items: stretch;
		min-height: calc(100svh - 88px);
	}
	.copy {
		display: flex;
		flex-direction: column;
		justify-content: space-between;
		gap: 48px;
		padding-bottom: 8px;
	}
	h1 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		letter-spacing: -0.02em;
		font-size: clamp(60px, 7.6vw, 132px);
		line-height: 0.94;
	}
	h1 span,
	h1 em {
		display: block;
	}
	.side {
		display: flex;
		flex-direction: column;
		gap: 28px;
		max-width: 360px;
	}
	.side p {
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
	.frame {
		height: min(calc(100svh - 120px), 900px);
		aspect-ratio: 4 / 5;
		max-width: 100%;
		justify-self: end;
		align-self: start;
	}
	.rise {
		animation: rise 1.4s var(--ease) var(--delay) both;
	}
	@keyframes rise {
		from {
			opacity: 0;
			transform: translate3d(0, 32px, 0);
		}
		to {
			opacity: 1;
			transform: none;
		}
	}
	@media (max-width: 900px) {
		.hero {
			grid-template-columns: 1fr;
			min-height: 0;
		}
		.frame {
			order: -1;
			height: auto;
			width: 100%;
			justify-self: stretch;
		}
	}
</style>
