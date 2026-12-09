<script>
	import { reveal } from '$lib/actions/reveal.js';
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';

	let { title, text, photoName, photoAlt, offset = 0 } = $props();
</script>

<article class="step reveal" use:reveal={offset} style:--offset="{offset}px">
	<PhotoPlaceholder name={photoName} alt={photoAlt} />
	<h3>{title}</h3>
	<p>{text}</p>
</article>

<style>
	.step {
		display: flex;
		flex-direction: column;
		gap: 16px;
		margin-top: var(--offset);
	}
	h3 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 30px;
	}
	p {
		margin: 0;
		color: var(--ink-muted);
	}
	@media (max-width: 720px) {
		.step {
			margin-top: 0;
		}
	}
</style>
