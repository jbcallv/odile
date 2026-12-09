<script>
	let { message } = $props();
</script>

{#if message}<p class="error" role="alert">{message}</p>{/if}

<style>
	.error {
		margin: 0;
		font-size: 14px;
		color: var(--error);
	}
</style>
