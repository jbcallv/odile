<script>
	import { onDestroy, onMount } from 'svelte';
	import { get } from 'svelte/store';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import ProgressLine from '$lib/components/ProgressLine.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { createAnalysis } from '$lib/api.js';
	import { analysis, photoPaths, quizAnswers } from '$lib/stores.js';

	const stages = ['Undertone', 'Skin tone', 'Face shape', 'Eyes', 'Lips', 'Features'];
	const stageDuration = 5000;

	let stage = $state(0);
	let failed = $state(false);
	let timer = null;

	function advanceStage() {
		stage = Math.min(stage + 1, stages.length - 1);
	}

	async function run() {
		failed = false;
		const paths = get(photoPaths);
		if (paths.length === 0) return goto('/app/capture');
		try {
			analysis.set(await createAnalysis(paths, get(quizAnswers)));
			await goto('/app/report');
		} catch {
			failed = true;
		}
	}

	onMount(() => {
		timer = setInterval(advanceStage, stageDuration);
		run();
	});

	onDestroy(() => clearInterval(timer));
</script>

<Screen centered>
	<Headline>Reading your <em>face.</em></Headline>
	<ProgressLine value={(stage + 1) / stages.length} />
	<SmallLabel>{stages[stage]}</SmallLabel>
	{#if failed}
		<ErrorNote message="Something went wrong while reading your photos." />
	{/if}
	{#snippet footer()}
		{#if failed}<Button onclick={run}>Try again</Button>{/if}
	{/snippet}
</Screen>
