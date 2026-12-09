<script>
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { formatPrice } from '$lib/money.js';

	let { product } = $props();

	let imageMissing = $state(false);

	const price = $derived(formatPrice(product.price_cents));
</script>

<article class="product">
	<div class="tile" style:--shade={product.hex}>
		{#if product.image_url && !imageMissing}
			<img src={product.image_url} alt="{product.brand} {product.name}" onerror={() => (imageMissing = true)} />
		{:else}
			<span class="swatch"></span>
		{/if}
	</div>
	<SmallLabel>{product.brand}</SmallLabel>
	<span class="name">{product.name}</span>
	<span class="shade"><span class="dot"></span>{product.shade}</span>
	{#if price}<span class="price">{price}</span>{/if}
	{#if product.url}<a class="buy" href={product.url} target="_blank" rel="noopener">Buy</a>{/if}
</article>

<style>
	.product {
		display: flex;
		flex-direction: column;
		gap: 4px;
	}
	.tile {
		aspect-ratio: 1 / 1;
		background: var(--paper-warm);
		display: flex;
		align-items: center;
		justify-content: center;
		margin-bottom: 8px;
	}
	img {
		width: 78%;
		height: 78%;
		object-fit: contain;
		mix-blend-mode: multiply;
	}
	.swatch {
		width: 40%;
		aspect-ratio: 1 / 1;
		background: var(--shade);
	}
	.name {
		font-size: 15px;
	}
	.shade {
		display: flex;
		align-items: center;
		gap: 8px;
		font-family: var(--font-display);
		font-style: italic;
	}
	.dot {
		width: 10px;
		height: 10px;
		background: var(--shade);
	}
	.price {
		color: var(--ink-muted);
	}
	.buy {
		align-self: flex-start;
		font-size: 14px;
		text-underline-offset: 4px;
	}
</style>
