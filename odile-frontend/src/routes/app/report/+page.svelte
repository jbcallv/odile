<script>
	import { onDestroy, onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import BackLink from '$lib/components/BackLink.svelte';
	import Button from '$lib/components/Button.svelte';
	import FindingView from '$lib/components/FindingView.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import PortraitFrame from '$lib/components/PortraitFrame.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { requireUser } from '$lib/auth.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { waitForPortrait } from '$lib/portrait.js';
	import { selfieUrl } from '$lib/selfies.js';

	let report = $state(null);
	let photoUrl = $state(null);
	let step = $state(0);
	let active = true;

	onDestroy(() => (active = false));

	const findings = $derived(report?.findings ?? []);
	const finding = $derived(findings[step - 1]);
	const isLast = $derived(step === findings.length);

	function next() {
		if (isLast) goto('/app/looks');
		else step += 1;
	}

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest) return goto('/app/quiz');
		report = latest.report;
		photoUrl = (await waitForPortrait(latest.id, () => active)) ?? (await selfieUrl(latest.photo_paths[0]));
	});
</script>

{#if report}
	{#if step === 0}
		<Screen padded={false} menu>
			<PortraitFrame url={photoUrl} alt="Your portrait" />
			<div class="intro">
				<Headline>Your face, <em>read.</em></Headline>
				<Lead>{report.summary}</Lead>
			</div>
			{#snippet footer()}<Button onclick={next}>Begin</Button>{/snippet}
		</Screen>
	{:else}
		<Screen centered menu>
			{#snippet header()}
				<BackLink href="/app/report" />
				<SmallLabel>{step} of {findings.length}</SmallLabel>
			{/snippet}
			<FindingView {finding} />
			{#snippet footer()}<Button onclick={next}>{isLast ? 'See your looks' : 'Next'}</Button>{/snippet}
		</Screen>
	{/if}
{/if}

<style>
	.intro {
		padding: 28px 24px 0;
		display: flex;
		flex-direction: column;
		gap: 12px;
	}
</style>
