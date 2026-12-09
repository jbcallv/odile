<script>
	let { tier, onselect } = $props();
</script>

<button type="button" class="tier" onclick={() => onselect(tier.key)}>
	<span class="name">{tier.name}</span>
	<span class="price">{tier.price}</span>
</button>

<style>
	.tier {
		display: flex;
		justify-content: space-between;
		align-items: baseline;
		background: none;
		border: 0;
		padding: 16px 0;
		width: 100%;
		text-align: left;
		cursor: pointer;
	}
	.name {
		font-family: var(--font-display);
		font-size: 24px;
	}
	.price {
		color: var(--ink-muted);
	}
</style>
