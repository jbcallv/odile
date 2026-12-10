<script>
	let { size = 64, color = 'var(--ink)' } = $props();
</script>

<span class="mark" style:font-size="{size}px" style:color aria-label="Odile" role="img">
	<span class="letter">o</span><span class="dot"></span>
</span>

<style>
	.mark {
		position: relative;
		display: inline-flex;
		align-items: flex-start;
		line-height: 1;
		font-family: var(--font-display);
		font-style: italic;
	}
	.letter {
		display: block;
		line-height: 0.8;
	}
	.dot {
		width: 0.11em;
		height: 0.11em;
		margin: 0.12em 0 0 0.04em;
		border-radius: 50%;
		background: currentColor;
	}
</style>
