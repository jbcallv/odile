<script>
	import { parallax } from '$lib/actions/parallax.js';
	import { brandPhotoSrcset, brandPhotoUrl } from '$lib/sitePhotos.js';

	let { name, alt, ratio = '4 / 5', drift = 0.06 } = $props();

	let missing = $state(false);
</script>

<div class="photo" style:aspect-ratio={ratio}>
	{#if !missing}
		<div class="drift" use:parallax={drift}>
			<img src={brandPhotoUrl(name)} srcset={brandPhotoSrcset(name)} sizes="(max-width: 700px) 100vw, 50vw" {alt} loading="lazy" onerror={() => (missing = true)} />
		</div>
	{/if}
</div>

<style>
	.photo {
		width: 100%;
		background: var(--photo-ground);
		overflow: hidden;
	}
	.drift {
		width: 100%;
		height: 100%;
		will-change: transform;
	}
	img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
		animation: reveal 1.2s var(--ease) both;
	}
	@keyframes reveal {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}
</style>
