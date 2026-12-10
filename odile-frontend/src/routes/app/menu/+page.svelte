<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import NavRow from '$lib/components/NavRow.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import Button from '$lib/components/Button.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import { deleteAccount } from '$lib/api.js';
	import { currentUser, signOut } from '$lib/auth.js';

	let email = $state('');
	let confirming = $state(false);
	let deleting = $state(false);
	let deleteError = $state('');

	async function erase() {
		deleting = true;
		deleteError = '';
		try {
			await deleteAccount();
			await signOut();
			goto('/');
		} catch {
			deleting = false;
			deleteError = 'We could not delete your account. Please try again.';
		}
	}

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
		<NavRow href="/privacy" title="Privacy and terms" />
	</nav>
	{#if confirming}
		<div class="confirm">
			<p>This erases your photos, portraits, looks and reports for good.</p>
			<Button onclick={erase} disabled={deleting}>{deleting ? 'Deleting' : 'Delete everything'}</Button>
			<TextLink onclick={() => (confirming = false)}>Keep my account</TextLink>
			<ErrorNote message={deleteError} />
		</div>
	{/if}
	{#snippet footer()}
		<div class="out">
			<TextLink onclick={leave}>Sign out</TextLink>
			{#if !confirming}<TextLink onclick={() => (confirming = true)}>Delete account</TextLink>{/if}
		</div>
	{/snippet}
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
		display: flex;
		gap: 24px;
	}
	.confirm {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 12px;
		margin-top: 24px;
	}
	.confirm p {
		margin: 0;
		color: var(--ink-muted);
		text-align: center;
	}
</style>
