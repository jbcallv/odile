<script>
	import { onMount } from 'svelte';
	import Annotation from '$lib/components/Annotation.svelte';
	import SlideProgress from '$lib/components/SlideProgress.svelte';
	import { nextIndex, startRotation } from '$lib/actions/rotation.js';
	import { brandPhotoUrl } from '$lib/sitePhotos.js';

	let { slides, interval = 8000 } = $props();

	let active = $state(-1);
	let stopRotation = () => {};

	function rotate() {
		stopRotation();
		stopRotation = startRotation(slides.length, interval, () => (active = nextIndex(active, slides.length)));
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

<section class="show" style:--duration="{interval}ms">
	{#each slides as slide, index (slide.name)}
		<figure
			class="slide"
			class:active={index === active}
			style:--x="{slide.focus.x}%"
			style:--y="{slide.focus.y}%"
			style:--zoom={slide.zoom}
		>
			<img src={brandPhotoUrl(slide.name)} alt={slide.alt} fetchpriority={index === 0 ? 'high' : 'auto'} />
			{#if index === active}
				<Annotation x={slide.focus.x} y={slide.focus.y} feature={slide.feature} advice={slide.advice} product={slide.product} />
			{/if}
		</figure>
	{/each}
	<div class="controls">
		<SlideProgress count={slides.length} active={active} duration={interval} onPick={pick} />
	</div>
</section>

<style>
	.show {
		position: relative;
		width: 100%;
		aspect-ratio: 16 / 9;
		max-height: 88svh;
		overflow: hidden;
		background: var(--photo-ground);
	}
	.slide {
		position: absolute;
		inset: 0;
		margin: 0;
		opacity: 0;
		transition: opacity 1.8s var(--ease);
	}
	.slide.active {
		opacity: 1;
	}
	img {
		width: 100%;
		height: 100%;
		object-fit: cover;
		display: block;
		transform-origin: var(--x) var(--y);
		transform: scale(1.02);
		transition: transform 0s linear 1.8s;
	}
	.active img {
		transform: scale(var(--zoom));
		transition: transform var(--duration) cubic-bezier(0.3, 0, 0.2, 1);
	}
	.controls {
		position: absolute;
		left: clamp(24px, 5vw, 80px);
		bottom: 28px;
	}
</style>
