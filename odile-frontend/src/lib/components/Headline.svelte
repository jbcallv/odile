<script>
	let { size = 40, children } = $props();
</script>

<h1 class="headline" style:font-size="{size}px">{@render children()}</h1>

<style>
	.headline {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		line-height: 1.1;
		letter-spacing: -0.015em;
	}
</style>
