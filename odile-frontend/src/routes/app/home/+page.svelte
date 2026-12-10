<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import Headline from '$lib/components/Headline.svelte';
	import NavRow from '$lib/components/NavRow.svelte';
	import SavedLookCard from '$lib/components/SavedLookCard.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { isLocked } from '$lib/access.js';
	import { fetchLookAccess } from '$lib/api.js';
	import { requireUser } from '$lib/auth.js';
	import { loadAnalysis } from '$lib/loadAnalysis.js';
	import { occasionLabel } from '$lib/occasions.js';
	import { selfieUrl } from '$lib/selfies.js';

	let access = $state(null);
	let looks = $state([]);
	let selfie = $state(null);

	function cardPhoto(occasion) {
		return access?.renders[occasion] ?? access?.portrait_url ?? selfie;
	}

	onMount(async () => {
		if (!(await requireUser())) return;
		const latest = await loadAnalysis();
		if (!latest) return goto('/app/quiz');
		looks = latest.report.looks;
		[access, selfie] = await Promise.all([fetchLookAccess(latest.id), selfieUrl(latest.photo_paths[0])]);
	});
</script>

<Screen menu>
	<SmallLabel>Welcome back</SmallLabel>
	<Headline size={38}>Your looks, <em>saved.</em></Headline>
	<div class="cards">
		{#each looks as look (look.occasion)}
			<SavedLookCard
				label={occasionLabel(look.occasion)}
				photoUrl={cardPhoto(look.occasion)}
				locked={isLocked(access, look.occasion) || !access?.renders[look.occasion]}
				href="/app/looks?look={look.occasion}"
			/>
		{/each}
	</div>
	<div class="rows">
		<NavRow href="/app/report" title="Your Face report" detail="Undertone · Face shape · Features" />
		<NavRow href="/app/looks" title="Your exact shade match" detail="Coming soon" />
		<NavRow href="/app/tiers" title="Have a look designed" detail="By our artists · $149" />
		<NavRow href="/app/capture" title="New selfies" detail="Start a new reading" />
	</div>
</Screen>

<style>
	.cards {
		display: flex;
		gap: 14px;
		margin: 8px -24px 0;
		padding: 0 24px;
		overflow-x: auto;
		scrollbar-width: none;
	}
	.rows {
		margin-top: 12px;
		border-top: 1px solid var(--hairline);
	}
</style>
