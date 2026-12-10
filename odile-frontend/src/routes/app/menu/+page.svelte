<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import NavRow from '$lib/components/NavRow.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { currentUser, signOut } from '$lib/auth.js';

	let email = $state('');

	async function leave() {
		await signOut();
		goto('/');
	}

	onMount(async () => {
		email = (await currentUser())?.email ?? '';
	});
</script>

<Screen>
	{#snippet header()}
		<Wordmark size={17} />
		<a class="close" href="/app/home" aria-label="Close menu">×</a>
	{/snippet}
	{#if email}<SmallLabel>Signed in as {email}</SmallLabel>{/if}
	<nav class="rows">
		<NavRow href="/app/home" title="Home" />
		<NavRow href="/app/looks" title="Your looks" />
		<NavRow href="/app/report" title="Your Face report" />
		<NavRow href="/app/tiers" title="Plans and bookings" />
		<NavRow href="/app/capture" title="New selfies" detail="Start a new reading" />
		<NavRow href="/" title="Visit the Odile website" />
	</nav>
	{#snippet footer()}<div class="out"><TextLink onclick={leave}>Sign out</TextLink></div>{/snippet}
</Screen>

<style>
	.close {
		font-size: 28px;
		line-height: 1;
		text-decoration: none;
		padding: 8px 0 8px 16px;
	}
	.rows {
		border-top: 1px solid var(--hairline);
	}
	.out {
		align-self: flex-start;
	}
</style>
