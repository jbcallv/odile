<script>
	let { beforeUrl, afterUrl } = $props();

	let split = $state(50);
	let stage = $state(null);
	let dragging = false;

	function moveTo(event) {
		const rect = stage.getBoundingClientRect();
		split = Math.min(100, Math.max(0, ((event.clientX - rect.left) / rect.width) * 100));
	}

	function start(event) {
		dragging = true;
		stage.setPointerCapture(event.pointerId);
		moveTo(event);
	}

	function move(event) {
		if (dragging) moveTo(event);
	}

	function stop() {
		dragging = false;
	}

	function nudge(event) {
		if (event.key === 'ArrowLeft') split = Math.max(0, split - 5);
		if (event.key === 'ArrowRight') split = Math.min(100, split + 5);
	}
</script>

<div
	class="compare"
	bind:this={stage}
	onpointerdown={start}
	onpointermove={move}
	onpointerup={stop}
	onpointercancel={stop}
	role="slider"
	tabindex="0"
	aria-label="Before and after"
	aria-valuemin="0"
	aria-valuemax="100"
	aria-valuenow={Math.round(split)}
	onkeydown={nudge}
>
	<img src={afterUrl} alt="With the look" draggable="false" />
	<img class="before" src={beforeUrl} alt="Without makeup" draggable="false" style:clip-path="inset(0 {100 - split}% 0 0)" />
	<span class="handle" style:left="{split}%"><span class="knob"></span></span>
	<span class="tag left">Before</span>
	<span class="tag right">After</span>
</div>

<style>
	.compare {
		position: relative;
		width: 100%;
		aspect-ratio: 3 / 4;
		overflow: hidden;
		touch-action: none;
		user-select: none;
		cursor: ew-resize;
		background: var(--photo-ground);
	}
	img {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.handle {
		position: absolute;
		top: 0;
		bottom: 0;
		width: 1px;
		background: #fff;
		transform: translateX(-0.5px);
	}
	.knob {
		position: absolute;
		top: 50%;
		left: 50%;
		width: 36px;
		height: 36px;
		margin: -18px 0 0 -18px;
		border: 1px solid #fff;
		border-radius: 50%;
		background: rgba(255, 255, 255, 0.22);
		backdrop-filter: blur(8px);
		-webkit-backdrop-filter: blur(8px);
	}
	.knob::before,
	.knob::after {
		content: '';
		position: absolute;
		top: 50%;
		width: 5px;
		height: 5px;
		border-top: 1px solid #fff;
		border-left: 1px solid #fff;
	}
	.knob::before {
		left: 9px;
		transform: translateY(-50%) rotate(-45deg);
	}
	.knob::after {
		right: 9px;
		transform: translateY(-50%) rotate(135deg);
	}
	.tag {
		position: absolute;
		bottom: 14px;
		padding: 5px 8px;
		background: rgba(255, 255, 255, 0.82);
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
	}
	.left {
		left: 14px;
	}
	.right {
		right: 14px;
	}
</style>
