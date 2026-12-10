<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import LookViewer from '$lib/components/LookViewer.svelte';
	import OccasionTabs from '$lib/components/OccasionTabs.svelte';
	import ProductCard from '$lib/components/ProductCard.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import { requireUser } from '$lib/auth.js';
	import { prepareFace } from '$lib/face/prepareFace.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { barePreview, quickPreview, refinedPreview } from '$lib/lookPreview.js';
	import { selfieUrl } from '$lib/selfies.js';
	import { occasionLabel } from '$lib/occasions.js';

	const labels = { full: 'Face', lips: 'Lips', eyes: 'Eyes', cheeks: 'Cheeks' };

	let analysisId = null;
	let face = null;
	let looks = $state([]);
	let occasion = $state(null);
	let previews = $state({});
	let refining = $state({});
	let showSteps = $state(false);

	const occasions = $derived(looks.map((look) => look.occasion));
	const look = $derived(looks.find((item) => item.occasion === occasion));
	const preview = $derived(previews[occasion]);

	async function refine(target) {
		refining[target.occasion] = true;
		const refined = await refinedPreview(analysisId, face, target, previews[target.occasion]).catch(() => null);
		previews[target.occasion] = refined ?? (await quickPreview(face, target));
		refining[target.occasion] = false;
	}

	async function showLook(target) {
		if (!face || previews[target.occasion]) return;
		previews[target.occasion] = await barePreview(face);
		refine(target);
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
		<div class="stage" class:applying={refining[occasion]}>
			<LookViewer fullUrl={preview.fullUrl} crops={preview.crops} {labels} />
			{#if refining[occasion]}
				<div class="applying-note"><SmallLabel>Applying your {occasionLabel(occasion)} look</SmallLabel></div>
			{/if}
		</div>
	{:else}
		<div class="waiting"><SmallLabel>Applying your look</SmallLabel></div>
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
	.stage {
		position: relative;
	}
	.applying :global(img) {
		filter: saturate(0.85) brightness(1.02);
	}
	.applying-note {
		position: absolute;
		left: 50%;
		bottom: 72px;
		transform: translateX(-50%);
		padding: 10px 16px;
		background: rgba(255, 255, 255, 0.86);
		backdrop-filter: blur(10px);
		-webkit-backdrop-filter: blur(10px);
		white-space: nowrap;
		animation: breathe 2.4s ease-in-out infinite;
	}
	@keyframes breathe {
		50% {
			opacity: 0.55;
		}
	}
	.waiting {
		aspect-ratio: 3 / 4;
		display: flex;
		align-items: center;
		justify-content: center;
		background: var(--paper-warm);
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
