<script>
	import MenuLink from '$lib/components/MenuLink.svelte';

	let { header, children, footer, centered = false, padded = true, menu = false } = $props();
</script>

<section class="screen">
	{#if header || menu}
		<div class="header">
			<div class="lead">{@render header?.()}</div>
			{#if menu}<MenuLink />{/if}
		</div>
	{/if}
	<div class="body" class:centered class:padded>{@render children()}</div>
	{#if footer}
		<div class="footer">{@render footer()}</div>
	{/if}
</section>

<style>
	.screen {
		flex: 1;
		display: flex;
		flex-direction: column;
		min-height: 100dvh;
	}
	.header {
		height: 44px;
		margin-top: max(env(safe-area-inset-top), 12px);
		padding: 0 24px;
		display: flex;
		align-items: center;
		justify-content: space-between;
	}
	.lead {
		flex: 1;
		min-width: 0;
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 16px;
	}
	.body {
		flex: 1;
		display: flex;
		flex-direction: column;
		gap: 20px;
	}
	.padded {
		padding: 40px 24px 0;
	}
	.centered {
		justify-content: center;
		padding-bottom: 80px;
	}
	.footer {
		padding: 24px 24px max(env(safe-area-inset-bottom), 40px);
		display: flex;
		flex-direction: column;
		gap: 16px;
	}
</style>
