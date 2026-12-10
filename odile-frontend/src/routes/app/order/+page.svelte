<script>
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { fetchLatestOrder } from '$lib/api.js';
	import { requireUser } from '$lib/auth.js';

	let paid = $state(false);

	const isConsultation = $derived(page.url.searchParams.get('tier') === 'consultation');

	onMount(async () => {
		if (!(await requireUser())) return;
		const order = await fetchLatestOrder().catch(() => null);
		paid = order?.status === 'paid';
	});
</script>

<Screen centered menu>
	<Wordmark size={20} />
	{#if isConsultation}
		<Headline>Your consultation is <em>booked.</em></Headline>
		<Lead>We will email you within a day to choose a time with your artist.</Lead>
	{:else}
		<Headline>Your look is <em>being designed.</em></Headline>
		<Lead>Your artist is working on it. We will let you know when it is ready.</Lead>
	{/if}
	{#if !paid}<Lead>Confirming your payment.</Lead>{/if}
	{#snippet footer()}<TextLink href="/app/report">Back to your report</TextLink>{/snippet}
</Screen>
