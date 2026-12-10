<script>
	import { occasionLabel } from '$lib/occasions.js';

	let { occasions, selected, onselect } = $props();
</script>

<div class="tabs" role="tablist">
	{#each occasions as occasion (occasion)}
		<button
			type="button"
			role="tab"
			class="tab"
			class:active={occasion === selected}
			aria-selected={occasion === selected}
			onclick={() => onselect(occasion)}
		>
			{occasionLabel(occasion)}
		</button>
	{/each}
</div>

<style>
	.tabs {
		display: flex;
		gap: 24px;
	}
	.tab {
		background: none;
		border: 0;
		padding: 8px 0;
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
		cursor: pointer;
	}
	.active {
		color: var(--ink);
		text-decoration: underline;
		text-underline-offset: 6px;
	}
</style>
