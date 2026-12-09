<script>
	import { applyLook } from '$lib/face/makeup.js';
	import { detectLandmarks } from '$lib/face/landmarker.js';
	import { loadImage } from '$lib/images.js';

	let { imageUrl, colors, showMakeup = true, onready = () => {} } = $props();

	let canvas = $state();
	let image = $state(null);
	let landmarks = $state(null);

	async function prepare(url) {
		image = await loadImage(url);
		landmarks = await detectLandmarks(image);
		onready({ landmarks, width: image.naturalWidth, height: image.naturalHeight });
	}

	function render() {
		canvas.width = image.naturalWidth;
		canvas.height = image.naturalHeight;
		const context = canvas.getContext('2d');
		context.drawImage(image, 0, 0);
		if (showMakeup && landmarks) applyLook(context, landmarks, colors);
	}

	$effect(() => {
		prepare(imageUrl);
	});

	$effect(() => {
		if (canvas && image) render();
	});
</script>

<canvas bind:this={canvas} class="portrait" aria-label="Your photo with the look applied"></canvas>

<style>
	.portrait {
		display: block;
		width: 100%;
		height: auto;
		background: var(--photo-ground);
	}
</style>
