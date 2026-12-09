<script>
	let { value = 0 } = $props();
</script>

<div class="track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow={Math.round(value * 100)}>
	<div class="fill" style:width="{value * 100}%"></div>
</div>

<style>
	.track {
		height: 1px;
		width: 100%;
		background: var(--hairline);
	}
	.fill {
		height: 1px;
		background: var(--ink);
		transition: width 1.2s var(--ease);
	}
</style>
