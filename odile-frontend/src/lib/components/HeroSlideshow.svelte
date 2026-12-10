<script>
	import Annotation from '$lib/components/Annotation.svelte';
	import { brandPhotoSrcset, brandPhotoUrl } from '$lib/sitePhotos.js';

	let { slides, active, duration } = $props();

	let current = $derived(slides[active]);
</script>

<div class="show" style:--duration="{duration}ms">
	<div class="photos">
		{#each slides as slide, index (slide.name)}
			<figure
				class="slide"
				class:active={index === active}
				style:--x="{slide.focus.x}%"
				style:--y="{slide.focus.y}%"
				style:--zoom={slide.zoom}
			>
				<img src={brandPhotoUrl(slide.name)} srcset={brandPhotoSrcset(slide.name)} sizes="(max-width: 700px) 100vw, 50vw" alt={slide.alt} fetchpriority={index === 0 ? 'high' : 'auto'} />
			</figure>
		{/each}
	</div>
	{#if current}
		{#key active}
			<Annotation focus={current.focus} tag={current.tag} feature={current.feature} product={current.product} />
		{/key}
	{/if}
</div>

<style>
	.show {
		position: relative;
		width: 100%;
		height: 100%;
		container-type: inline-size;
	}
	.photos {
		position: absolute;
		inset: 0;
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
</style>
