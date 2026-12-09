<script>
	let { onclick, icon, children } = $props();
</script>

<button type="button" class="provider" {onclick}>
	{@render icon()}
	{@render children()}
</button>

<style>
	.provider {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 12px;
		height: 52px;
		width: 100%;
		border: 1px solid var(--ink);
		background: var(--paper);
		font-size: 16px;
		cursor: pointer;
	}
</style>
