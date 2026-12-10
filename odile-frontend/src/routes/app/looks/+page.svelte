<script>
	import { onDestroy, onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Button from '$lib/components/Button.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import LockedLook from '$lib/components/LockedLook.svelte';
	import LockedRow from '$lib/components/LockedRow.svelte';
	import PaywallSheet from '$lib/components/PaywallSheet.svelte';
	import LoadingScene from '$lib/components/LoadingScene.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import LookViewer from '$lib/components/LookViewer.svelte';
	import OccasionTabs from '$lib/components/OccasionTabs.svelte';
	import ProductCard from '$lib/components/ProductCard.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import TextLink from '$lib/components/TextLink.svelte';
	import { page } from '$app/state';
	import { isLocked, needsChoice } from '$lib/access.js';
	import { fetchLookAccess, startCheckout } from '$lib/api.js';
	import { requireUser } from '$lib/auth.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { lookPreview } from '$lib/lookPreview.js';
	import { selfieUrl } from '$lib/selfies.js';
	import { currentOccasion, occasionLabel } from '$lib/occasions.js';

	const labels = { full: 'Face', lips: 'Lips', eyes: 'Eyes', cheeks: 'Cheeks' };

	let analysisId = null;
	let active = true;
	let looks = $state([]);
	let occasion = $state(null);
	let previews = $state({});
	let status = $state({});
	let showSteps = $state(false);
	let access = $state(null);
	let selfie = $state(null);
	let paywall = $state(false);
	let buying = $state(false);

	const occasions = $derived(looks.map((look) => look.occasion));
	const look = $derived(looks.find((item) => item.occasion === occasion));
	const preview = $derived(previews[occasion]);
	const shownProducts = $derived(preview?.products?.length ? preview.products : (look?.products ?? []));

	const locked = (target) => isLocked(access, target);

	function claim(occasion) {
		if (!access.paid && !access.purchased?.includes(occasion) && !access.unlocked.includes(occasion)) access.unlocked = [...access.unlocked, occasion];
	}

	async function buyLook() {
		buying = true;
		try {
			const { url } = await startCheckout('look', analysisId, occasion);
			window.location.href = url;
		} catch {
			buying = false;
		}
	}

	async function waitForPurchase(target) {
		for (let tries = 0; tries < 15 && active; tries += 1) {
			if (access.purchased?.includes(target) || access.paid) return;
			await new Promise((resolve) => setTimeout(resolve, 2000));
			access = await fetchLookAccess(analysisId);
		}
	}

	async function render(target, retry = false) {
		status[target.occasion] = 'loading';
		claim(target.occasion);
		try {
			previews[target.occasion] = await lookPreview(analysisId, target, {
				retry,
				isActive: () => active,
				onCrops: (crops, sharpUrl) => {
					const current = previews[target.occasion];
					if (current) previews[target.occasion] = { ...current, crops, fullUrl: sharpUrl ?? current.fullUrl };
				}
			});
			status[target.occasion] = previews[target.occasion] ? 'done' : 'failed';
			if (previews[target.occasion] && !access.unlocked.includes(target.occasion)) access.unlocked = [...access.unlocked, target.occasion];
		} catch (error) {
			status[target.occasion] = error.status === 402 ? 'locked' : error.busy ? 'busy' : 'failed';
			if (error.status === 402) access.unlocked = access.unlocked.filter((item) => item !== target.occasion);
		}
	}

	function showLook(target) {
		if (!analysisId || !target || locked(target.occasion) || status[target.occasion] === 'loading' || previews[target.occasion]) return;
		render(target);
	}

	function startOccasion() {
		const asked = currentOccasion(page.url.searchParams.get('look'));
		const ready = access.unlocked[0];
		return occasions.includes(asked) ? asked : (ready ?? occasions[0]);
	}

	const busyMessage = 'Odile is very busy right now. Nothing was used up, so try again in a few minutes.';

	function loadingMessages(label) {
		return ['Reading your features', 'Matching your shades', `Applying your ${label} look`, 'Blending in high resolution', 'Finishing the details'];
	}

	function selectOccasion(next) {
		occasion = next;
		showSteps = false;
		showLook(looks.find((item) => item.occasion === next));
	}

	onDestroy(() => (active = false));

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest) return goto('/app/quiz');
		analysisId = latest.id;
		access = await fetchLookAccess(latest.id);
		if (needsChoice(access) && !page.url.searchParams.get('look')) return goto('/app/choose');
		looks = latest.report.looks;
		occasion = startOccasion();
		if (page.url.searchParams.get('paid')) await waitForPurchase(occasion);
		selfie = access.portrait_url ?? (await selfieUrl(latest.photo_paths[0]));
		if (look) showLook(look);
	});
</script>

<Screen padded={false} menu>
	{#snippet header()}
		<OccasionTabs {occasions} selected={occasion} onselect={selectOccasion} {locked} />
	{/snippet}
	{#if occasion && (locked(occasion) || status[occasion] === 'locked')}
		<LockedLook photoUrl={selfie} label={occasionLabel(occasion)} description={look?.description ?? ''} onunlock={() => (paywall = true)} />
	{:else if preview}
		<LookViewer fullUrl={preview.fullUrl} crops={preview.crops} beforeUrl={preview.beforeUrl} {labels} />
	{:else if status[occasion] === 'failed' || status[occasion] === 'busy'}
		<div class="failed">
			<ErrorNote message={status[occasion] === 'busy' ? busyMessage : "We couldn't finish this look. Please try again."} />
			<TextLink onclick={() => render(look, true)}>Try again</TextLink>
		</div>
	{:else}
		{#key occasion}
			<LoadingScene title="Your <em>{occasionLabel(occasion ?? '')}</em> look" messages={loadingMessages(occasionLabel(occasion ?? ''))} expectedSeconds={90} />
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
			<div class="extras">
				<LockedRow title="Step-by-step on your face" detail="Coming soon" />
				<LockedRow title="Your exact shade match" detail="Coming soon" />
			</div>
			<div class="products">
				{#each shownProducts as product (product.id)}<ProductCard {product} />{/each}
			</div>
		</div>
	{/if}
	{#snippet footer()}<Button href="/app/tiers">Have a look designed for you</Button>{/snippet}
</Screen>

{#if paywall}<PaywallSheet label={occasionLabel(occasion)} priceCents={access?.look_price_cents ?? 499} busy={buying} onbuy={buyLook} onclose={() => (paywall = false)} />{/if}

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
	.extras {
		border-top: 1px solid var(--hairline);
		margin-top: 8px;
	}
	.products {
		display: grid;
		grid-template-columns: repeat(2, minmax(0, 1fr));
		gap: 24px 16px;
		margin-top: 16px;
	}
</style>
