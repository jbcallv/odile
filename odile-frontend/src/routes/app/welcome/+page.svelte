<script>
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';

	const lastStep = 2;
	let step = $state(0);

	function next() {
		if (step === lastStep) goto('/app/sign-in');
		else step += 1;
	}
</script>

<Screen centered>
	{#if step === 0}
		<Headline>Beauty advice about <em>your</em> face.</Headline>
		<Lead>Honest, expert advice on what suits you.</Lead>
	{:else if step === 1}
		<Headline size={36}>Three selfies.<br />An honest reading.<br /><em>Looks that suit you.</em></Headline>
		<Lead>About two minutes, at home, by a window.</Lead>
	{:else}
		<Headline>Your photos stay <em>private.</em></Headline>
		<Lead>Never sold, only used to design your looks. Delete them whenever you like.</Lead>
		<p class="consent">By continuing you agree to the <a href="/terms">Terms</a> and <a href="/privacy">Privacy Policy</a>, including the use of your selfies to read your features and design your looks.</p>
	{/if}
	{#snippet footer()}
		<Button onclick={next}>{step === lastStep ? 'Agree and begin' : 'Continue'}</Button>
		<TextLink href="/app/sign-in">I have an account</TextLink>
	{/snippet}
</Screen>

<style>
	.consent {
		margin: 0;
		font-size: 13px;
		line-height: 1.5;
		color: var(--ink-muted);
	}
	.consent a {
		color: inherit;
	}
</style>
