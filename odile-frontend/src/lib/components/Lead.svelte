<script>
	let { children } = $props();
</script>

<p class="lead">{@render children()}</p>

<style>
	.lead {
		margin: 0;
		max-width: 320px;
		color: var(--ink-muted);
	}
</style>
