<script>
	let { children } = $props();
</script>

<div class="frame">{@render children()}</div>

<style>
	.frame {
		max-width: 440px;
		min-height: 100dvh;
		margin: 0 auto;
		display: flex;
		flex-direction: column;
	}
</style>
