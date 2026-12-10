<script>
	import { inView } from '$lib/actions/inView.js';
	import { brandPhotoSrcset, brandPhotoUrl } from '$lib/sitePhotos.js';

	let { faces, columns = 3 } = $props();

	function delay(index) {
		return (Math.floor(index / columns) + (index % columns)) * 180;
	}
</script>

<div class="grid" style:--columns={columns} use:inView>
	{#each faces as face, index (face.name)}
		<figure class="cell" style:--delay="{delay(index)}ms">
			<img src={brandPhotoUrl(face.name)} srcset={brandPhotoSrcset(face.name)} sizes="(max-width: 700px) 33vw, 22vw" alt="An Odile {face.look.toLowerCase()} result" loading="lazy" />
			<figcaption>{face.look}</figcaption>
		</figure>
	{/each}
</div>

<style>
	.grid {
		display: grid;
		grid-template-columns: repeat(var(--columns), 1fr);
		gap: clamp(6px, 1vw, 12px);
	}
	.cell {
		position: relative;
		margin: 0;
		aspect-ratio: 4 / 5;
		overflow: hidden;
		background: var(--photo-ground);
	}
	img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
		opacity: 0;
		transform: scale(1.08);
		filter: blur(8px);
		transition:
			opacity 1.1s var(--ease) var(--delay),
			transform 1.4s var(--ease) var(--delay),
			filter 1.1s var(--ease) var(--delay);
	}
	figcaption {
		position: absolute;
		left: 10px;
		bottom: 10px;
		padding: 5px 8px;
		background: rgba(255, 255, 255, 0.82);
		backdrop-filter: blur(8px);
		-webkit-backdrop-filter: blur(8px);
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		opacity: 0;
		transition: opacity 0.8s var(--ease) calc(var(--delay) + 600ms);
	}
	.grid:global(.in-view) img {
		opacity: 1;
		transform: none;
		filter: none;
	}
	.grid:global(.in-view) figcaption {
		opacity: 1;
	}
	@media (max-width: 600px) {
		figcaption {
			display: none;
		}
	}
</style>
