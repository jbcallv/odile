<script>
	import { onMount } from 'svelte';
	import { get } from 'svelte/store';
	import { goto } from '$app/navigation';
	import BackLink from '$lib/components/BackLink.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TierOption from '$lib/components/TierOption.svelte';
	import { startCheckout } from '$lib/api.js';
	import { requireUser } from '$lib/auth.js';
	import { tiers } from '$lib/money.js';
	import { analysis } from '$lib/stores.js';

	let errorMessage = $state('');

	async function choose(tierKey) {
		if (tierKey === 'free') return goto('/app/report');
		try {
			const { url } = await startCheckout(tierKey, get(analysis)?.id ?? null);
			window.location.href = url;
		} catch {
			errorMessage = 'Checkout did not open. Please try again.';
		}
	}

	onMount(requireUser);
</script>

<Screen menu>
	{#snippet header()}<BackLink href="/app/looks" />{/snippet}
	<Headline>Go <em>further.</em></Headline>
	<div class="tiers">
		{#each tiers as tier (tier.key)}<TierOption {tier} onselect={choose} />{/each}
	</div>
	<ErrorNote message={errorMessage} />
	{#snippet footer()}
		<Lead>A look designed for you by hand, or time of your own with the artist who made it.</Lead>
	{/snippet}
</Screen>

<style>
	.tiers {
		display: flex;
		flex-direction: column;
		margin-top: 16px;
	}
</style>
