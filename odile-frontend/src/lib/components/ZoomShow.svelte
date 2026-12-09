<script>
	import { onDestroy } from 'svelte';
	import MakeupPortrait from '$lib/components/MakeupPortrait.svelte';
	import { focusAreas } from '$lib/face/focus.js';

	let { imageUrl, colors, showMakeup = true, interval = 3200 } = $props();

	let areas = $state([]);
	let index = $state(0);
	let timer = null;

	const current = $derived(areas[index] ?? { x: 0.5, y: 0.5, zoom: 1 });

	function advance() {
		index = (index + 1) % areas.length;
	}

	function handleReady({ landmarks, width, height }) {
		if (!landmarks) return;
		areas = focusAreas(landmarks, width, height);
		clearInterval(timer);
		timer = setInterval(advance, interval);
	}

	onDestroy(() => clearInterval(timer));
</script>

<div class="viewport">
	<div
		class="stage"
		style:transform-origin="{current.x * 100}% {current.y * 100}%"
		style:transform="scale({current.zoom})"
	>
		<MakeupPortrait {imageUrl} {colors} {showMakeup} onready={handleReady} />
	</div>
</div>

<style>
	.viewport {
		overflow: hidden;
		width: 100%;
	}
	.stage {
		transition:
			transform 2.4s var(--ease),
			transform-origin 2.4s var(--ease);
	}
</style>
