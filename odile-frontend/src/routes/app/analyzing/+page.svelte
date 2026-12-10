<script>
	import { onMount } from 'svelte';
	import { get } from 'svelte/store';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import LoadingScene from '$lib/components/LoadingScene.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import { createAnalysis } from '$lib/api.js';
	import { analysis, photoPaths, quizAnswers } from '$lib/stores.js';

	const messages = ['Reading your undertone', 'Mapping your skin tone', 'Studying your face shape', 'Looking at your eyes', 'Looking at your lips', 'Choosing your shades', 'Writing your report'];

	let failed = $state(false);
	let busy = $state(false);

	async function run() {
		failed = false;
		busy = false;
		const paths = get(photoPaths);
		if (paths.length === 0) return goto('/app/capture');
		try {
			analysis.set(await createAnalysis(paths, get(quizAnswers)));
			await goto('/app/report');
		} catch (error) {
			busy = error.status === 503;
			failed = true;
		}
	}

	onMount(run);
</script>

<Screen centered>
	{#if failed}
		<ErrorNote message={busy ? 'Odile is very busy right now. Your photos are saved, so try again in a few minutes.' : 'Something went wrong while reading your photos.'} />
	{:else}
		<LoadingScene title="Reading your <em>face.</em>" {messages} expectedSeconds={35} />
	{/if}
	{#snippet footer()}
		{#if failed}<Button onclick={run}>Try again</Button>{/if}
	{/snippet}
</Screen>
