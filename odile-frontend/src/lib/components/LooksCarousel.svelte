<script>
	import { onMount } from 'svelte';
	import { nextIndex, startRotation } from '$lib/actions/rotation.js';
	import { brandPhotoUrl } from '$lib/sitePhotos.js';

	let { looks, heading, interval = 5000 } = $props();

	let active = $state(0);
	let stopRotation = () => {};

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
	<div class="frame">
		{#each looks as look, index (look.name)}
			<img class:active={index === active} src={brandPhotoUrl(look.name)} alt={look.alt} loading="lazy" />
		{/each}
	</div>
	<div class="side">
	{@render heading?.()}
	<ol class="names">
		{#each looks as look, index (look.name)}
			<li class:active={index === active}>
				<button onclick={() => pick(index)}>{look.title}</button>
				<p>{look.text}</p>
				{#if index === active}
					<span class="timer"></span>
				{/if}
			</li>
		{/each}
	</ol>
	</div>
</div>

<style>
	.carousel {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr));
		gap: clamp(48px, 6vw, 120px);
		align-items: center;
	}
	.side {
		display: flex;
		flex-direction: column;
		gap: 56px;
	}
	.frame {
		position: relative;
		aspect-ratio: 4 / 5;
		max-height: calc(100svh - 176px);
		overflow: hidden;
		background: var(--photo-ground);
	}
	img {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
		opacity: 0;
		transform: scale(1.06);
		transition:
			opacity 1.4s var(--ease),
			transform 0s linear 1.4s;
	}
	img.active {
		opacity: 1;
		transform: scale(1);
		transition:
			opacity 1.4s var(--ease),
			transform var(--duration) var(--ease);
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
		position: relative;
		color: var(--ink-faint);
		transition: color 0.8s var(--ease);
	}
	li.active {
		color: var(--ink);
	}
	button {
		padding: 0;
		border: 0;
		background: none;
		cursor: pointer;
		font-family: var(--font-display);
		font-size: clamp(36px, 4vw, 60px);
		line-height: 1;
		letter-spacing: -0.02em;
	}
	p {
		margin: 12px 0 0;
		max-height: 0;
		overflow: hidden;
		opacity: 0;
		color: var(--ink-muted);
		transition:
			max-height 0.8s var(--ease),
			opacity 0.8s var(--ease);
	}
	.active p {
		max-height: 80px;
		opacity: 1;
	}
	.timer {
		display: block;
		margin-top: 20px;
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
