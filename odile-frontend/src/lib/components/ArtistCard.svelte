<script>
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';

	let { artist } = $props();
</script>

<article class="artist">
	<PhotoPlaceholder name={artist.photo} alt="Portrait of {artist.name}" drift={0.03} />
	<h3>{artist.name}</h3>
	<span>{artist.specialty}</span>
</article>

<style>
	.artist {
		display: flex;
		flex-direction: column;
		gap: 12px;
	}
	h3 {
		margin: 4px 0 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 24px;
	}
	span {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
