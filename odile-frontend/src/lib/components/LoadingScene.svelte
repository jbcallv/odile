<script>
	import { onMount } from 'svelte';

	let { title, messages, expectedSeconds = 45 } = $props();

	const letters = ['O', 'D', 'I', 'L', 'E'];

	let index = $state(0);

	onMount(() => {
		const timer = setInterval(() => (index = Math.min(index + 1, messages.length - 1)), (expectedSeconds * 1000) / messages.length);
		return () => clearInterval(timer);
	});
</script>

<div class="scene" style:--expected="{expectedSeconds}s">
	<div class="mark" aria-label="Odile" role="img">
		{#each letters as letter, position (position)}
			<span class="letter" style:--order={position}>{letter}</span>
		{/each}
		<span class="sheen" aria-hidden="true"></span>
	</div>
	<span class="rule"></span>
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
		gap: 28px;
		padding: 48px 32px;
		text-align: center;
	}
	.mark {
		position: relative;
		display: flex;
		gap: 0.42em;
		padding-left: 0.42em;
		overflow: hidden;
		font-family: var(--font-mark);
		font-weight: 300;
		font-size: 40px;
		line-height: 1.2;
		color: var(--ink);
	}
	.letter {
		display: inline-block;
		animation: write 5.6s cubic-bezier(0.2, 0, 0, 1) infinite;
		animation-delay: calc(var(--order) * 0.14s);
	}
	.sheen {
		position: absolute;
		inset: -20% auto -20% 0;
		width: 40%;
		background: linear-gradient(100deg, transparent, rgba(255, 255, 255, 0.85), transparent);
		animation: sweep 5.6s ease-in-out infinite;
	}
	.rule {
		width: 72px;
		height: 1px;
		background: var(--ink);
		transform-origin: center;
		animation: rule 5.6s cubic-bezier(0.2, 0, 0, 1) infinite;
	}
	h1 {
		margin: 12px 0 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 32px;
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
	@keyframes write {
		0% {
			opacity: 0;
			transform: translateY(0.35em);
			filter: blur(6px);
		}
		14%,
		78% {
			opacity: 1;
			transform: none;
			filter: blur(0);
		}
		92%,
		100% {
			opacity: 0;
			transform: translateY(-0.2em);
			filter: blur(4px);
		}
	}
	@keyframes sweep {
		0%,
		30% {
			transform: translateX(-120%);
		}
		60%,
		100% {
			transform: translateX(320%);
		}
	}
	@keyframes rule {
		0% {
			transform: scaleX(0);
			opacity: 0;
		}
		20%,
		78% {
			transform: scaleX(1);
			opacity: 1;
		}
		92%,
		100% {
			transform: scaleX(0);
			opacity: 0;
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
