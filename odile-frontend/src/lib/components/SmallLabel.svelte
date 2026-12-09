<script>
	let { children } = $props();
</script>

<span class="label">{@render children()}</span>

<style>
	.label {
		font-family: var(--font-mono);
		font-size: 10px;
		line-height: 16px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
