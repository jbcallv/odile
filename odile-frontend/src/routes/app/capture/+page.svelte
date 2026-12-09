<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import BackLink from '$lib/components/BackLink.svelte';
	import ErrorNote from '$lib/components/ErrorNote.svelte';
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import Screen from '$lib/components/Screen.svelte';
	import SelfieInput from '$lib/components/SelfieInput.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';
	import { angles } from '$lib/angles.js';
	import { requireUser } from '$lib/auth.js';
	import { resizeImage } from '$lib/images.js';
	import { uploadSelfie } from '$lib/selfies.js';
	import { photoPaths } from '$lib/stores.js';

	let user = null;
	let index = $state(0);
	let paths = $state([]);
	let busy = $state(false);
	let errorMessage = $state('');

	const angle = $derived(angles[index]);

	async function finish() {
		photoPaths.set(paths);
		await goto('/app/analyzing');
	}

	async function handleSelfie(file) {
		busy = true;
		errorMessage = '';
		try {
			const blob = await resizeImage(file);
			paths = [...paths, await uploadSelfie(user.id, angle.key, blob)];
			if (paths.length === angles.length) await finish();
			else index += 1;
		} catch {
			errorMessage = 'That photo did not upload. Please try again.';
		} finally {
			busy = false;
		}
	}

	onMount(async () => {
		user = await requireUser();
	});
</script>

<Screen centered>
	{#snippet header()}
		<BackLink href="/app/quiz" />
		<SmallLabel>{index + 1} of {angles.length}</SmallLabel>
	{/snippet}
	<SmallLabel>{angle.title}</SmallLabel>
	<Headline>{angle.hint}</Headline>
	<Lead>Soft daylight, no flash, hair away from your face.</Lead>
	<ErrorNote message={errorMessage} />
	{#snippet footer()}
		{#if busy}
			<Lead>Saving your photo…</Lead>
		{:else}
			<SelfieInput label="Take photo" onselect={handleSelfie} />
		{/if}
	{/snippet}
</Screen>
