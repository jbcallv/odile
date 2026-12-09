<script>
	import { brandPhotoUrl } from '$lib/sitePhotos.js';

	let { name, alt, ratio = '4 / 5' } = $props();

	let missing = $state(false);
</script>

<div class="photo" style:aspect-ratio={ratio}>
	{#if !missing}
		<img src={brandPhotoUrl(name)} {alt} loading="lazy" onerror={() => (missing = true)} />
	{/if}
</div>

<style>
	.photo {
		width: 100%;
		background: var(--photo-ground);
		overflow: hidden;
	}
	img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
		animation: reveal 0.9s var(--ease) both;
	}
	@keyframes reveal {
		from {
			opacity: 0;
			transform: scale(1.02);
		}
		to {
			opacity: 1;
			transform: scale(1);
		}
	}
</style>
