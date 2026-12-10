<script>
	let { size = 22 } = $props();
</script>

<span class="wordmark" style:font-size="{size}px">ODILE</span>

<style>
	.wordmark {
		font-family: var(--font-mark);
		font-weight: 400;
		letter-spacing: 0.34em;
		margin-right: -0.34em;
		line-height: 1;
		color: var(--ink);
		white-space: nowrap;
	}
</style>
