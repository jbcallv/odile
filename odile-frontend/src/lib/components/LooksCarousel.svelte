<script>
	import { onMount } from 'svelte';
	import { nextIndex, startRotation } from '$lib/actions/rotation.js';
	import { brandPhotoSrcset, brandPhotoUrl } from '$lib/sitePhotos.js';

	let { looks, heading, interval = 5000 } = $props();

	const slots = ['main', 'upper', 'lower'];

	let active = $state(0);
	let stopRotation = () => {};

	function slotFor(index) {
		return slots[(index - active + looks.length) % looks.length];
	}

	function rotate() {
		stopRotation();
		stopRotation = startRotation(looks.length, interval, () => (active = nextIndex(active, looks.length)));
	}

	function pick(index) {
		active = index;
		rotate();
	}

	onMount(() => {
		rotate();
		return () => stopRotation();
	});
</script>

<div class="carousel" style:--duration="{interval}ms">
	<div class="stage">
		{#each looks as look, index (look.name)}
			<button class="tile {slotFor(index)}" onclick={() => pick(index)} aria-label="Show {look.title}">
				<img src={brandPhotoUrl(look.name)} srcset={brandPhotoSrcset(look.name)} sizes="(max-width: 700px) 70vw, 35vw" alt={look.alt} loading="lazy" />
			</button>
		{/each}
	</div>
	<div class="side">
		{@render heading?.()}
		<ol class="names">
			{#each looks as look, index (look.name)}
				<li class:active={index === active}>
					<button onclick={() => pick(index)}>{look.title}</button>
				</li>
			{/each}
		</ol>
		<div class="caption">
			{#key active}<p>{looks[active].text}</p>{/key}
			{#key active}<span class="timer"></span>{/key}
		</div>
	</div>
</div>

<style>
	.carousel {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr));
		gap: clamp(48px, 6vw, 120px);
		align-items: center;
	}
	.stage {
		position: relative;
		aspect-ratio: 5 / 4;
		max-height: calc(100svh - 176px);
	}
	.tile {
		position: absolute;
		padding: 0;
		border: 0;
		overflow: hidden;
		background: var(--photo-ground);
		cursor: pointer;
		transition:
			left 1.2s var(--ease),
			top 1.2s var(--ease),
			width 1.2s var(--ease),
			height 1.2s var(--ease),
			opacity 1.2s var(--ease);
	}
	.tile img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.main {
		left: 0;
		top: 0;
		width: 64%;
		height: 100%;
		z-index: 2;
	}
	.upper {
		left: 67%;
		top: 0;
		width: 33%;
		height: 48.5%;
		opacity: 0.92;
		z-index: 1;
	}
	.lower {
		left: 67%;
		top: 51.5%;
		width: 33%;
		height: 48.5%;
		opacity: 0.92;
		z-index: 1;
	}
	.side {
		display: flex;
		flex-direction: column;
		gap: 40px;
	}
	.names {
		list-style: none;
		margin: 0;
		padding: 0;
		display: flex;
		flex-direction: column;
		gap: 28px;
	}
	li {
		color: var(--ink-faint);
		transition: color 0.8s var(--ease);
	}
	li.active {
		color: var(--ink);
	}
	li button {
		padding: 0;
		border: 0;
		background: none;
		cursor: pointer;
		color: inherit;
		font-family: var(--font-display);
		font-size: clamp(36px, 4vw, 60px);
		line-height: 1;
		letter-spacing: -0.02em;
	}
	.caption {
		min-height: 72px;
		display: flex;
		flex-direction: column;
		gap: 20px;
	}
	p {
		margin: 0;
		color: var(--ink-muted);
		animation: appear 0.8s var(--ease) both;
	}
	@keyframes appear {
		from {
			opacity: 0;
			transform: translateY(6px);
		}
	}
	.timer {
		display: block;
		width: 120px;
		height: 1px;
		background: var(--ink);
		transform-origin: left;
		animation: timer var(--duration) linear both;
	}
	@keyframes timer {
		from {
			transform: scaleX(0);
		}
		to {
			transform: scaleX(1);
		}
	}
</style>
