<script>
	let { label, ratio = '4 / 5' } = $props();
</script>

<div class="placeholder" style:aspect-ratio={ratio}>{label}</div>

<style>
	.placeholder {
		width: 100%;
		background: var(--photo-ground);
		display: flex;
		align-items: flex-end;
		padding: 12px;
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
