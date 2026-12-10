<script>
	import { onMount } from 'svelte';
	import BrandMark from '$lib/components/BrandMark.svelte';

	let { title, messages, expectedSeconds = 45 } = $props();

	let index = $state(0);

	onMount(() => {
		const timer = setInterval(() => (index = Math.min(index + 1, messages.length - 1)), (expectedSeconds * 1000) / messages.length);
		return () => clearInterval(timer);
	});
</script>

<div class="scene" style:--expected="{expectedSeconds}s">
	<div class="halo">
		<span class="ring"></span>
		<span class="ring late"></span>
		<div class="mark"><BrandMark size={96} /></div>
	</div>
	{#if title}<h1>{@html title}</h1>{/if}
	<div class="message">
		{#key index}<p>{messages[index]}</p>{/key}
	</div>
	<div class="track"><span class="fill"></span></div>
</div>

<style>
	.scene {
		flex: 1;
		min-height: 70dvh;
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		gap: 36px;
		padding: 48px 32px;
		text-align: center;
	}
	.halo {
		position: relative;
		width: 200px;
		height: 200px;
		display: flex;
		align-items: center;
		justify-content: center;
	}
	.ring {
		position: absolute;
		inset: 0;
		border: 1px solid var(--hairline);
		border-radius: 50%;
		animation: pulse 3.6s var(--ease) infinite;
	}
	.ring.late {
		animation-delay: 1.8s;
	}
	.mark {
		animation: breathe 3.6s ease-in-out infinite;
	}
	h1 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 34px;
		line-height: 1.1;
		letter-spacing: -0.01em;
	}
	.message {
		height: 20px;
	}
	p {
		margin: 0;
		font-family: var(--font-mono);
		font-size: 11px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
		animation: swap 0.9s var(--ease) both;
	}
	.track {
		width: 160px;
		height: 1px;
		background: var(--hairline);
		overflow: hidden;
	}
	.fill {
		display: block;
		height: 100%;
		background: var(--ink);
		transform-origin: left;
		animation: progress var(--expected) cubic-bezier(0.2, 0.6, 0.3, 1) forwards;
	}
	@keyframes pulse {
		from {
			transform: scale(0.55);
			opacity: 0;
		}
		30% {
			opacity: 1;
		}
		to {
			transform: scale(1.15);
			opacity: 0;
		}
	}
	@keyframes breathe {
		50% {
			transform: scale(1.04);
			opacity: 0.82;
		}
	}
	@keyframes swap {
		from {
			opacity: 0;
			transform: translateY(6px);
		}
		to {
			opacity: 1;
			transform: none;
		}
	}
	@keyframes progress {
		from {
			transform: scaleX(0.02);
		}
		to {
			transform: scaleX(0.94);
		}
	}
</style>
