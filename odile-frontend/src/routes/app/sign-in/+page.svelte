<script>
	import AppleIcon from '$lib/components/AppleIcon.svelte';
	import BackLink from '$lib/components/BackLink.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import GoogleIcon from '$lib/components/GoogleIcon.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import ProviderButton from '$lib/components/ProviderButton.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { signInWithEmail, signInWithProvider } from '$lib/auth.js';

	let showEmail = $state(false);
	let email = $state('');
	let emailSent = $state(false);
	let errorMessage = $state('');

	async function sendEmailLink(event) {
		event.preventDefault();
		const { error } = await signInWithEmail(email);
		if (error) errorMessage = 'We could not send the link. Please check the address.';
		else emailSent = true;
	}

	async function signInWith(provider) {
		const { error } = await signInWithProvider(provider);
		if (error) errorMessage = 'Sign in did not work. Please try again.';
	}
</script>

<Screen centered>
	{#snippet header()}<BackLink href="/app/welcome" />{/snippet}
	<Wordmark size={26} />
	{#if emailSent}
		<Lead>Check your email for a link to sign in.</Lead>
	{/if}
	<ErrorNote message={errorMessage} />
	{#snippet footer()}
		{#if showEmail}
			<form class="email" onsubmit={sendEmailLink}>
				<label for="email">Email</label>
				<input id="email" type="email" required autocomplete="email" bind:value={email} />
				<button type="submit">Send link</button>
			</form>
		{:else}
			<ProviderButton onclick={() => signInWith('apple')}>
				{#snippet icon()}<AppleIcon />{/snippet}
				Continue with Apple
			</ProviderButton>
			<ProviderButton onclick={() => signInWith('google')}>
				{#snippet icon()}<GoogleIcon />{/snippet}
				Continue with Google
			</ProviderButton>
			<TextLink onclick={() => (showEmail = true)}>Continue with email</TextLink>
		{/if}
	{/snippet}
</Screen>

<style>
	.email {
		display: flex;
		flex-direction: column;
		gap: 12px;
	}
	label {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	input {
		border: 0;
		border-bottom: 1px solid var(--ink-muted);
		padding: 8px 0;
		font-size: 17px;
		outline: none;
	}
	input:focus {
		border-bottom-color: var(--ink);
	}
	button {
		height: 52px;
		border: 1px solid var(--ink);
		background: var(--paper);
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		cursor: pointer;
	}
</style>
