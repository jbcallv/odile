<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import BackLink from '$lib/components/BackLink.svelte';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import OptionList from '$lib/components/OptionList.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { requireUser } from '$lib/auth.js';
	import { answered, questions, toggled } from '$lib/quiz.js';
	import { quizAnswers } from '$lib/stores.js';

	let index = $state(0);
	let answers = $state({});

	const question = $derived(questions[index]);
	const isLast = $derived(index === questions.length - 1);

	function choose(option) {
		answers[question.key] = question.multiple ? toggled(answers[question.key], option, question.none) : option;
	}

	function next() {
		if (!isLast) {
			index += 1;
			return;
		}
		quizAnswers.set(answers);
		goto('/app/capture');
	}

	onMount(requireUser);
</script>

<Screen>
	{#snippet header()}
		<BackLink href="/app/sign-in" />
		<SmallLabel>{index + 1} of {questions.length}</SmallLabel>
	{/snippet}
	<Headline size={32}>{question.prompt}</Headline>
	{#if question.multiple}<div class="hint"><SmallLabel>Pick any</SmallLabel></div>{/if}
	<OptionList options={question.options} selected={answers[question.key]} onselect={choose} />
	{#snippet footer()}
		<Button onclick={next} disabled={!answered(question, answers[question.key])}>Continue</Button>
	{/snippet}
</Screen>

<style>
	.hint {
		margin-top: -4px;
	}
</style>
