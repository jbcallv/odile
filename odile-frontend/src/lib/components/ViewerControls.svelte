<script>
	let { label, position, total, onprevious, onnext } = $props();
</script>

<div class="controls">
	<button type="button" class="arrow" aria-label="Previous view" onclick={onprevious}>
		<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true"><path d="M15 5l-7 7 7 7" /></svg>
	</button>
	<span class="label">{label} · {position} / {total}</span>
	<button type="button" class="arrow" aria-label="Next view" onclick={onnext}>
		<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true"><path d="M9 5l7 7-7 7" /></svg>
	</button>
</div>

<style>
	.controls {
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 8px 12px;
	}
	.arrow {
		width: 44px;
		height: 44px;
		display: flex;
		align-items: center;
		justify-content: center;
		background: none;
		border: 0;
		cursor: pointer;
	}
	.label {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
