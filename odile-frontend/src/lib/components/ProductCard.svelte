<script>
	import { formatPrice } from '$lib/money.js';

	let { product } = $props();

	let imageMissing = $state(false);

	const price = $derived(formatPrice(product.price_cents));
</script>

<article class="product" style:--shade={product.hex}>
	<div class="tile">
		{#if product.image_url && !imageMissing}
			<img src={product.image_url} alt="{product.brand} {product.name}" onerror={() => (imageMissing = true)} />
		{:else}
			<span class="swatch"></span>
		{/if}
	</div>
	<span class="brand">{product.brand}</span>
	<span class="name">{product.name}</span>
	<span class="shade">
		{#if product.hex}<span class="dot"></span>{/if}
		<span>{product.shade}</span>
	</span>
	<span class="foot">
		{#if price}<span class="price">{price}</span>{/if}
		{#if product.url}<a class="buy" href={product.url} target="_blank" rel="noopener">Buy</a>{/if}
	</span>
</article>

<style>
	.product {
		display: flex;
		flex-direction: column;
		gap: 6px;
		min-width: 0;
	}
	.tile {
		aspect-ratio: 1 / 1;
		margin-bottom: 8px;
		background: var(--paper-warm);
		display: flex;
		align-items: center;
		justify-content: center;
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
		border-radius: 50%;
		background: var(--shade);
	}
	.brand {
		font-family: var(--font-mono);
		font-size: 10px;
		line-height: 14px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	.name {
		font-size: 15px;
		line-height: 20px;
		min-height: 40px;
		display: -webkit-box;
		-webkit-line-clamp: 2;
		line-clamp: 2;
		-webkit-box-orient: vertical;
		overflow: hidden;
	}
	.shade {
		display: flex;
		align-items: center;
		gap: 8px;
		font-size: 14px;
		line-height: 20px;
		color: var(--ink-muted);
	}
	.dot {
		width: 9px;
		height: 9px;
		flex: none;
		border-radius: 50%;
		background: var(--shade);
		box-shadow: inset 0 0 0 1px rgba(0, 0, 0, 0.08);
	}
	.foot {
		display: flex;
		align-items: baseline;
		justify-content: space-between;
		margin-top: 4px;
		font-size: 14px;
	}
	.price {
		color: var(--ink);
	}
	.buy {
		text-underline-offset: 4px;
	}
</style>
