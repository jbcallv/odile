<script>
	let { title, text, action, href } = $props();
</script>

<article class="price">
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
		margin: 0;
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
