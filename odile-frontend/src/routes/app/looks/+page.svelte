<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import LoadingScene from '$lib/components/LoadingScene.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import LookViewer from '$lib/components/LookViewer.svelte';
	import OccasionTabs from '$lib/components/OccasionTabs.svelte';
	import ProductCard from '$lib/components/ProductCard.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import { requireUser } from '$lib/auth.js';
	import { prepareFace } from '$lib/face/prepareFace.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { barePreview, refinedPreview } from '$lib/lookPreview.js';
	import { selfieUrl } from '$lib/selfies.js';
	import { occasionLabel } from '$lib/occasions.js';

	const labels = { full: 'Face', lips: 'Lips', eyes: 'Eyes', cheeks: 'Cheeks' };

	let analysisId = null;
	let face = null;
	let looks = $state([]);
	let occasion = $state(null);
	let previews = $state({});
	let status = $state({});
	let showSteps = $state(false);

	const occasions = $derived(looks.map((look) => look.occasion));
	const look = $derived(looks.find((item) => item.occasion === occasion));
	const preview = $derived(previews[occasion]);

	async function render(target) {
		status[target.occasion] = 'loading';
		const fallback = await barePreview(face);
		const rendered = await refinedPreview(analysisId, face, target, fallback).catch(() => null);
		if (rendered) previews[target.occasion] = rendered;
		status[target.occasion] = rendered ? 'done' : 'failed';
	}

	function showLook(target) {
		if (!face || !target || status[target.occasion] === 'loading' || previews[target.occasion]) return;
		render(target);
	}

	function loadingMessages(label) {
		return ['Reading your features', 'Matching your shades', `Applying your ${label} look`, 'Blending in high resolution', 'Finishing the details'];
	}

	function selectOccasion(next) {
		occasion = next;
		showSteps = false;
		showLook(looks.find((item) => item.occasion === next));
	}

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest) return goto('/app/quiz');
		analysisId = latest.id;
		looks = latest.report.looks;
		occasion = looks[0]?.occasion ?? null;
		face = await prepareFace(await selfieUrl(latest.photo_paths[0]));
		if (look) showLook(look);
	});
</script>

<Screen padded={false}>
	{#snippet header()}
		<OccasionTabs {occasions} selected={occasion} onselect={selectOccasion} />
	{/snippet}
	{#if preview}
		<LookViewer fullUrl={preview.fullUrl} crops={preview.crops} {labels} />
	{:else if status[occasion] === 'failed'}
		<div class="failed">
			<ErrorNote message="We couldn't finish this look. Please try again." />
			<TextLink onclick={() => render(look)}>Try again</TextLink>
		</div>
	{:else}
		{#key occasion}
			<LoadingScene title="Your <em>{occasionLabel(occasion ?? '')}</em> look" messages={loadingMessages(occasionLabel(occasion ?? ''))} expectedSeconds={65} />
		{/key}
	{/if}
	{#if look}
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
	.failed {
		min-height: 60dvh;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		gap: 20px;
		padding: 32px;
	}
	.details {
		padding: 24px 24px 0;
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
