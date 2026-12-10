<script>
	import PhotoPlaceholder from '$lib/components/PhotoPlaceholder.svelte';

	let { title, text, action, href, photo = null } = $props();
</script>

<article class="price">
	{#if photo}<PhotoPlaceholder name={photo} alt="" drift={0.03} />{/if}
	<h3>{title}</h3>
	<p>{text}</p>
	<a {href}>{action}</a>
</article>

<style>
	.price {
		display: flex;
		flex-direction: column;
		gap: 12px;
	}
	h3 {
		margin: 4px 0 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 30px;
	}
	p {
		margin: 0;
		color: var(--ink-muted);
	}
	a {
		align-self: flex-start;
		text-decoration: none;
		border-bottom: 1px solid var(--ink);
	}
</style>
