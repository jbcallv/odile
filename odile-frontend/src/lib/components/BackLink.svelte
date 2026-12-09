<script>
	let { href } = $props();
</script>

<a {href} class="back" aria-label="Back">
	<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true">
		<path d="M15 5l-7 7 7 7" />
	</svg>
</a>

<style>
	.back {
		width: 44px;
		height: 44px;
		display: flex;
		align-items: center;
	}
</style>
