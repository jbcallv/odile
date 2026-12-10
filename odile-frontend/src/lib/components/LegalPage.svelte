<script>
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { config } from '$lib/config.js';

	let { title, sections } = $props();
</script>

<svelte:head><title>{title} · Odile</title></svelte:head>

<main>
	<a class="home" href="/" aria-label="Odile home"><Wordmark size={20} /></a>
	<h1>{title}</h1>
	<p class="updated">Updated {config.legalUpdated}</p>
	{#each sections as section (section.title)}
		<section>
			<h2>{section.title}</h2>
			{#each section.body as paragraph (paragraph)}<p>{paragraph}</p>{/each}
		</section>
	{/each}
	{#if config.contactEmail}
		<section>
			<h2>Contact</h2>
			<p><a href={`mailto:${config.contactEmail}`}>{config.contactEmail}</a></p>
		</section>
	{/if}
</main>

<style>
	main {
		max-width: 680px;
		margin: 0 auto;
		padding: 40px 24px 96px;
	}
	.home {
		display: inline-block;
		margin-bottom: 48px;
		text-decoration: none;
	}
	h1 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 44px;
		line-height: 1.05;
	}
	.updated {
		margin: 12px 0 40px;
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	section {
		padding: 24px 0;
		border-top: 1px solid var(--hairline);
	}
	h2 {
		margin: 0 0 12px;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 24px;
	}
	p {
		margin: 0 0 12px;
		line-height: 1.6;
		color: var(--ink);
	}
</style>
