<script>
	let { count, active, duration, onPick } = $props();
</script>

<div class="progress">
	{#each Array.from({ length: count }, (_, index) => index) as index (index)}
		<button class="bar" aria-label="Show slide {index + 1}" onclick={() => onPick(index)}>
			{#if index === active}
				<span class="fill" style:animation-duration="{duration}ms"></span>
			{/if}
		</button>
	{/each}
</div>

<style>
	.progress {
		display: flex;
		gap: 8px;
	}
	.bar {
		position: relative;
		width: 48px;
		height: 18px;
		padding: 0;
		border: 0;
		background: none;
		cursor: pointer;
	}
	.bar::before,
	.fill {
		content: '';
		position: absolute;
		left: 0;
		right: 0;
		top: 50%;
		height: 1px;
	}
	.bar::before {
		background: rgba(20, 20, 20, 0.18);
	}
	.fill {
		background: var(--ink);
		transform-origin: left;
		animation: fill linear both;
	}
	@keyframes fill {
		from {
			transform: scaleX(0);
		}
		to {
			transform: scaleX(1);
		}
	}
</style>
