<script>
	let { href = null, onclick = null, disabled = false, quiet = false, children } = $props();
</script>

{#if href}
	<a {href} class="button" class:quiet>{@render children()}</a>
{:else}
	<button type="button" class="button" class:quiet {onclick} {disabled}>{@render children()}</button>
{/if}

<style>
	.button {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 12px;
		height: 52px;
		width: 100%;
		padding: 0 24px;
		border: 1px solid var(--ink);
		background: var(--paper);
		color: var(--ink);
		font-family: var(--font-sans);
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		text-decoration: none;
		cursor: pointer;
		transition: background-color 0.4s var(--ease);
	}
	.button:hover {
		background: var(--paper-warm);
	}
	.button:focus-visible {
		outline: 1px solid var(--ink);
		outline-offset: 3px;
	}
	.button:disabled {
		color: var(--ink-faint);
		border-color: var(--hairline);
		cursor: default;
	}
	.quiet {
		border-color: var(--hairline);
	}
</style>
