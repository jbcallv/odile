<script>
	import AppleIcon from '$lib/components/AppleIcon.svelte';

	let { compact = false, label = 'Download on the App Store' } = $props();
</script>

<a class="store" class:compact href="/app"><AppleIcon />{label}</a>

<style>
	.store {
		align-self: flex-start;
		height: 52px;
		padding: 0 28px;
		display: inline-flex;
		align-items: center;
		gap: 10px;
		border: 1px solid var(--ink);
		text-decoration: none;
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		white-space: nowrap;
		transition: background 0.4s var(--ease);
	}
	.store:hover {
		background: var(--paper-warm);
	}
	.compact {
		height: 40px;
		padding: 0 18px;
		font-size: 10px;
		gap: 8px;
	}
	.store :global(svg) {
		width: 15px;
		height: 15px;
	}
</style>
