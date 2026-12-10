<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import LookChoice from '$lib/components/LookChoice.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import { requireUser } from '$lib/auth.js';
	import { lookChoices } from '$lib/lookChoices.js';
	import { occasionLabel } from '$lib/occasions.js';
	import { firstLook } from '$lib/quiz.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { quizAnswers } from '$lib/stores.js';

	let suggested = $state(firstLook($quizAnswers));
	let chosen = $state(firstLook($quizAnswers));
	const ordered = $derived([...lookChoices].sort((first, second) => (second.occasion === suggested) - (first.occasion === suggested)));

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest?.quiz?.vibe) return;
		suggested = firstLook(latest.quiz);
		chosen = suggested;
	});
</script>

<Screen menu>
	<Headline size={36}>Choose your <em>first look.</em></Headline>
	<Lead>It's yours free. Unlock the others anytime.</Lead>
	<div class="choices">
		{#each ordered as look (look.occasion)}
			<LookChoice {look} selected={chosen === look.occasion} onselect={() => (chosen = look.occasion)} />
		{/each}
	</div>
	{#snippet footer()}
		<Button onclick={() => goto(`/app/looks?look=${chosen}`)}>Make my {occasionLabel(chosen)} look</Button>
	{/snippet}
</Screen>

<style>
	.choices {
		display: flex;
		flex-direction: column;
		gap: 12px;
		margin-top: 8px;
	}
</style>
