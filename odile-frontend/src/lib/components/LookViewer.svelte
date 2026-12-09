<script>
	import { onDestroy } from 'svelte';
	import ViewerControls from '$lib/components/ViewerControls.svelte';

	let { fullUrl, crops, labels } = $props();

	const zoomDuration = 900;
	const fadeDelay = 650;
	const swipeDistance = 40;

	let index = $state(0);
	let zoomIndex = $state(0);
	let revealed = $state(false);
	let swipeStart = null;
	let timers = [];

	const views = $derived([{ key: 'full', box: [0, 0, 1, 1] }, ...crops]);
	const target = $derived(views[zoomIndex] ?? views[0]);
	const scale = $derived(1 / target.box[2]);
	const originX = $derived(target.box[2] < 1 ? (target.box[0] / (1 - target.box[2])) * 100 : 50);
	const originY = $derived(target.box[3] < 1 ? (target.box[1] / (1 - target.box[3])) * 100 : 50);

	function clearTimers() {
		timers.forEach(clearTimeout);
		timers = [];
	}

	function later(action, delay) {
		timers.push(setTimeout(action, delay));
	}

	function goTo(next) {
		clearTimers();
		index = (next + views.length) % views.length;
		revealed = false;
		later(() => (zoomIndex = index), 250);
		if (index > 0) later(() => (revealed = true), 250 + fadeDelay);
	}

	function startSwipe(event) {
		swipeStart = event.clientX;
	}

	function endSwipe(event) {
		if (swipeStart === null) return;
		const distance = event.clientX - swipeStart;
		swipeStart = null;
		if (Math.abs(distance) > swipeDistance) goTo(index + (distance < 0 ? 1 : -1));
	}

	onDestroy(clearTimers);
</script>

<div class="viewer">
	<div class="stage" role="group" aria-label="Look viewer" onpointerdown={startSwipe} onpointerup={endSwipe}>
		<img
			class="full"
			src={fullUrl}
			alt="Your face with the look applied"
			draggable="false"
			style:transform-origin="{originX}% {originY}%"
			style:transform="scale({scale})"
			style:transition-duration="{zoomDuration}ms"
		/>
		{#each crops as crop, cropIndex (crop.key)}
			<img
				class="crop"
				src={crop.url}
				alt="{labels[crop.key]}, close up"
				draggable="false"
				class:visible={revealed && index === cropIndex + 1}
			/>
		{/each}
	</div>
	<ViewerControls
		label={labels[views[index].key]}
		position={index + 1}
		total={views.length}
		onprevious={() => goTo(index - 1)}
		onnext={() => goTo(index + 1)}
	/>
</div>

<style>
	.stage {
		position: relative;
		width: 100%;
		aspect-ratio: 3 / 4;
		overflow: hidden;
		background: var(--paper);
		touch-action: pan-y;
		user-select: none;
	}
	.full,
	.crop {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.full {
		transition-property: transform, transform-origin;
		transition-timing-function: var(--ease);
	}
	.crop {
		opacity: 0;
		transition: opacity 0.5s var(--ease);
	}
	.visible {
		opacity: 1;
	}
</style>
