<script>
	let { options, selected = null, onselect } = $props();
</script>

<div class="options">
	{#each options as option (option)}
		<button type="button" class="option" class:selected={option === selected} onclick={() => onselect(option)}>
			{option}
		</button>
	{/each}
</div>

<style>
	.options {
		display: flex;
		flex-direction: column;
	}
	.option {
		background: none;
		border: 0;
		padding: 14px 0;
		text-align: left;
		font-size: 18px;
		color: var(--ink-muted);
		cursor: pointer;
	}
	.selected {
		color: var(--ink);
		text-decoration: underline;
		text-underline-offset: 6px;
	}
</style>
