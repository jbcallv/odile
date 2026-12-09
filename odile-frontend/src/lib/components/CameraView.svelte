<script>
	import { onDestroy, onMount } from 'svelte';
	import { captureFrame, openFrontCamera, stopCamera } from '$lib/camera.js';

	let { oncapture, onunavailable, disabled = false } = $props();

	let video = $state();
	let stream = null;

	async function start() {
		try {
			stream = await openFrontCamera();
			video.srcObject = stream;
		} catch {
			onunavailable();
		}
	}

	async function capture() {
		oncapture(await captureFrame(video));
	}

	onMount(start);
	onDestroy(() => stopCamera(stream));
</script>

<div class="camera">
	<video bind:this={video} autoplay playsinline muted></video>
	<div class="guide" aria-hidden="true"></div>
	<button type="button" class="shutter" aria-label="Take photo" onclick={capture} {disabled}>
		<span></span>
	</button>
</div>

<style>
	.camera {
		position: relative;
		width: 100%;
		aspect-ratio: 3 / 4;
		background: var(--photo-ground);
		overflow: hidden;
	}
	video {
		width: 100%;
		height: 100%;
		object-fit: cover;
		transform: scaleX(-1);
	}
	.guide {
		position: absolute;
		left: 20%;
		top: 12%;
		width: 60%;
		height: 66%;
		border: 1px solid #ffffff;
		border-radius: 9999px;
	}
	.shutter {
		position: absolute;
		left: 50%;
		bottom: 20px;
		transform: translateX(-50%);
		width: 72px;
		height: 72px;
		border-radius: 9999px;
		border: 1px solid #ffffff;
		background: none;
		display: flex;
		align-items: center;
		justify-content: center;
		cursor: pointer;
	}
	.shutter span {
		width: 60px;
		height: 60px;
		border-radius: 9999px;
		background: #ffffff;
	}
	.shutter:disabled {
		opacity: 0.4;
	}
</style>
