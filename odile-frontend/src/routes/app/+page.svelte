<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { currentUser } from '$lib/auth.js';

	const splashDuration = 1400;

	async function nextPath() {
		const user = await currentUser();
		return user ? '/app/report' : '/app/welcome';
	}

	onMount(() => {
		const timer = setTimeout(async () => goto(await nextPath()), splashDuration);
		return () => clearTimeout(timer);
	});
</script>

<div class="splash"><Wordmark size={80} /></div>

<style>
	.splash {
		min-height: 100dvh;
		display: flex;
		align-items: center;
		justify-content: center;
	}
</style>
