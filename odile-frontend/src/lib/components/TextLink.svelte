<script>
	let { href = null, onclick = null, children } = $props();
</script>

{#if href}
	<a {href} class="link">{@render children()}</a>
{:else}
	<button type="button" class="link" {onclick}>{@render children()}</button>
{/if}

<style>
	.link {
		align-self: center;
		background: none;
		border: 0;
		padding: 4px;
		font-size: 14px;
		color: var(--ink-muted);
		text-decoration: none;
		cursor: pointer;
	}
</style>
