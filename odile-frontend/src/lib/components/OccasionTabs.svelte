<script>
	import LockIcon from '$lib/components/LockIcon.svelte';
	import { occasionLabel } from '$lib/occasions.js';

	let { occasions, selected, onselect, locked = () => false } = $props();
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
			{occasionLabel(occasion)}{#if locked(occasion)}<LockIcon />{/if}
		</button>
	{/each}
</div>

<style>
	.tabs {
		display: flex;
		gap: 20px;
	}
	.tab {
		display: inline-flex;
		align-items: center;
		gap: 5px;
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
