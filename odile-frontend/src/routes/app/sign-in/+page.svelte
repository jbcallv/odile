<script>
	import { onDestroy } from 'svelte';
	import AppleIcon from '$lib/components/AppleIcon.svelte';
	import BackLink from '$lib/components/BackLink.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import GoogleIcon from '$lib/components/GoogleIcon.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import ProviderButton from '$lib/components/ProviderButton.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';
	import { signInWithEmail, signInWithProvider } from '$lib/auth.js';
	import { config } from '$lib/config.js';

	const resendSeconds = 60;
	const offers = (provider) => config.oauthProviders.includes(provider);

	let email = $state('');
	let sentTo = $state('');
	let sending = $state(false);
	let waitSeconds = $state(0);
	let errorMessage = $state('');
	let timer = null;

	function startCountdown() {
		waitSeconds = resendSeconds;
		clearInterval(timer);
		timer = setInterval(() => {
			waitSeconds -= 1;
			if (waitSeconds <= 0) clearInterval(timer);
		}, 1000);
	}

	function explain(error) {
		if (error.status === 429) return 'We just sent you a link. Check your inbox and spam, or try again in a minute.';
		return 'We could not send the link. Please check the address.';
	}

	async function sendEmailLink(event) {
		event.preventDefault();
		if (sending || waitSeconds > 0) return;
		sending = true;
		errorMessage = '';
		const { error } = await signInWithEmail(email.trim());
		sending = false;
		if (error) {
			errorMessage = explain(error);
			if (error.status === 429) startCountdown();
			return;
		}
		sentTo = email.trim();
		startCountdown();
	}

	async function signInWith(provider) {
		const { error } = await signInWithProvider(provider);
		if (error) errorMessage = 'Sign in did not work. Please try again.';
	}

	onDestroy(() => clearInterval(timer));
</script>

<Screen centered>
	{#snippet header()}<BackLink href="/app/welcome" />{/snippet}
	<Wordmark size={26} />
	{#if sentTo}
		<Lead>We sent a sign-in link to {sentTo}. Open it on this phone. It can take a minute, so check spam too.</Lead>
	{:else}
		<Lead>Sign in with your email. We'll send you a link, no password needed.</Lead>
	{/if}
	<ErrorNote message={errorMessage} />
	{#snippet footer()}
		{#if offers('apple')}
			<ProviderButton onclick={() => signInWith('apple')}>
				{#snippet icon()}<AppleIcon />{/snippet}
				Continue with Apple
			</ProviderButton>
		{/if}
		{#if offers('google')}
			<ProviderButton onclick={() => signInWith('google')}>
				{#snippet icon()}<GoogleIcon />{/snippet}
				Continue with Google
			</ProviderButton>
		{/if}
		<form class="email" onsubmit={sendEmailLink}>
			<label for="email">Email</label>
			<input id="email" type="email" required autocomplete="email" bind:value={email} />
			<button type="submit" disabled={sending || waitSeconds > 0}>
				{#if sending}Sending{:else if waitSeconds > 0}Resend in {waitSeconds}s{:else if sentTo}Resend link{:else}Send link{/if}
			</button>
		</form>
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
		border-radius: 0;
	}
	input:focus {
		border-bottom-color: var(--ink);
	}
	button {
		height: 52px;
		border: 1px solid var(--ink);
		background: var(--paper);
		color: var(--ink);
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		cursor: pointer;
	}
	button:disabled {
		border-color: var(--hairline);
		color: var(--ink-faint);
		cursor: default;
	}
</style>
