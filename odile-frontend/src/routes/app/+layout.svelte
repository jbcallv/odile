<script>
	import AppFrame from '$lib/components/AppFrame.svelte';

	let { children } = $props();
</script>

<AppFrame>{@render children()}</AppFrame>
