<script>
	import Annotation from '$lib/components/Annotation.svelte';
	import { brandPhotoUrl } from '$lib/sitePhotos.js';

	let { slides, active, duration } = $props();
</script>

<div class="show" style:--duration="{duration}ms">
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
				<Annotation focus={slide.focus} tag={slide.tag} feature={slide.feature} product={slide.product} />
			{/if}
		</figure>
	{/each}
</div>

<style>
	.show {
		position: relative;
		width: 100%;
		height: 100%;
		overflow: hidden;
		container-type: inline-size;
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
