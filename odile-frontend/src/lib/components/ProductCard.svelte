<script>
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { formatPrice } from '$lib/money.js';

	let { product } = $props();

	const price = $derived(formatPrice(product.price_cents));
</script>

<article class="product">
	<SmallLabel>{product.brand}</SmallLabel>
	<span class="name">{product.name}</span>
	<span class="shade"><span class="swatch" style:background={product.hex}></span>{product.shade}</span>
	{#if price}<span class="price">{price}</span>{/if}
	{#if product.url}<a class="buy" href={product.url} target="_blank" rel="noopener">Buy</a>{/if}
</article>

<style>
	.product {
		display: flex;
		flex-direction: column;
		gap: 4px;
	}
	.name {
		font-size: 16px;
	}
	.shade {
		display: flex;
		align-items: center;
		gap: 8px;
		font-family: var(--font-display);
		font-style: italic;
	}
	.swatch {
		width: 12px;
		height: 12px;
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
