<script>
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';
	import ResultsGrid from '$lib/components/ResultsGrid.svelte';
	import { reveal } from '$lib/actions/reveal.js';
	import { resultFaces } from '$lib/looks.js';
</script>

<div class="results">
	<div class="lead">
		<div class="intro reveal" use:reveal>
			<h2>Every face, <em>its own look.</em></h2>
			<p>Each look is designed for one face by our beauty team and our AI artist, then checked before you see it.</p>
		</div>
		<div class="stack">
			<div class="first"><PhotoPlaceholder name="natural-2" alt="A soft glam look result" /></div>
			<div class="second"><PhotoPlaceholder name="baddie-2" alt="A full glam look result" /></div>
		</div>
	</div>
	<div class="grid"><ResultsGrid faces={resultFaces} /></div>
</div>

<style>
	.results {
		display: grid;
		grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
		gap: clamp(48px, 7vw, 96px);
		align-items: start;
	}
	.lead {
		display: flex;
		flex-direction: column;
		gap: 64px;
	}
	.intro {
		display: flex;
		flex-direction: column;
		gap: 24px;
		max-width: 400px;
	}
	h2 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: clamp(44px, 5vw, 64px);
		line-height: 1.02;
		letter-spacing: -0.02em;
	}
	p {
		margin: 0;
		color: var(--ink-muted);
	}
	.stack {
		position: relative;
		height: clamp(420px, 42vw, 560px);
	}
	.first {
		position: absolute;
		left: 0;
		top: 0;
		width: 62%;
	}
	.second {
		position: absolute;
		right: 0;
		bottom: 0;
		width: 52%;
		box-shadow: 0 0 0 12px var(--paper);
	}
	.grid {
		margin-top: clamp(0px, 8vw, 120px);
	}
	@media (max-width: 900px) {
		.results {
			grid-template-columns: 1fr;
		}
		.stack {
			display: none;
		}
		.grid {
			margin-top: 0;
		}
	}
</style>
