<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import OccasionTabs from '$lib/components/OccasionTabs.svelte';
	import ProductCard from '$lib/components/ProductCard.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import ZoomShow from '$lib/components/ZoomShow.svelte';
	import { requireUser } from '$lib/auth.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { selfieUrl } from '$lib/selfies.js';

	let looks = $state([]);
	let photoUrl = $state(null);
	let occasion = $state('everyday');
	let showMakeup = $state(true);
	let showSteps = $state(false);

	const occasions = $derived(looks.map((look) => look.occasion));
	const look = $derived(looks.find((item) => item.occasion === occasion));

	function selectOccasion(next) {
		occasion = next;
		showSteps = false;
	}

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest) return goto('/app/quiz');
		looks = latest.report.looks;
		photoUrl = await selfieUrl(latest.photo_paths[0]);
	});
</script>

<Screen padded={false}>
	{#snippet header()}
		<OccasionTabs {occasions} selected={occasion} onselect={selectOccasion} />
		<TextLink onclick={() => (showMakeup = !showMakeup)}>{showMakeup ? 'Before' : 'After'}</TextLink>
	{/snippet}
	{#if look && photoUrl}
		<ZoomShow imageUrl={photoUrl} colors={look.colors} {showMakeup} />
		<div class="details">
			<Headline size={34}>{look.name}</Headline>
			<Lead>{look.description}</Lead>
			{#if showSteps}
				<ol class="steps">
					{#each look.steps as stepText, stepIndex (stepIndex)}<li>{stepText}</li>{/each}
				</ol>
			{:else}
				<TextLink onclick={() => (showSteps = true)}>How to wear it</TextLink>
			{/if}
			<div class="products">
				{#each look.products as product (product.id)}<ProductCard {product} />{/each}
			</div>
		</div>
	{/if}
	{#snippet footer()}<Button href="/app/tiers">Have a look designed for you</Button>{/snippet}
</Screen>

<style>
	.details {
		padding: 28px 24px 0;
		display: flex;
		flex-direction: column;
		gap: 16px;
	}
	.steps {
		margin: 0;
		padding-left: 20px;
		color: var(--ink-muted);
		display: flex;
		flex-direction: column;
		gap: 8px;
	}
	.products {
		display: grid;
		grid-template-columns: repeat(2, minmax(0, 1fr));
		gap: 24px 16px;
		margin-top: 16px;
	}
</style>
