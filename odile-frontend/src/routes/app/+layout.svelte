<script>
	import { onMount } from 'svelte';
	import AppFrame from '$lib/components/AppFrame.svelte';
	import { warmUpServer } from '$lib/warmUp.js';

	let { children } = $props();

	onMount(warmUpServer);
</script>

<AppFrame>{@render children()}</AppFrame>
