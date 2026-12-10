<script>
	import SlideProgress from '$lib/components/SlideProgress.svelte';

	let { slide, index, count, duration, onPick } = $props();
</script>

<div class="caption">
	{#key index}
		<div class="text">
			<span class="feature">{String(index + 1).padStart(2, '0')} · {slide.feature}<span class="product">&nbsp;· {slide.product}</span></span>
			<p class="advice">{slide.advice}</p>
		</div>
	{/key}
	<SlideProgress {count} active={index} {duration} {onPick} />
</div>

<style>
	.caption {
		display: flex;
		flex-direction: column;
		gap: 20px;
		max-width: 360px;
		padding-top: 28px;
		border-top: 1px solid var(--hairline);
	}
	.product {
		display: none;
	}
	.text {
		min-height: 96px;
		animation: fade 1s var(--ease) 0.4s both;
	}
	.feature {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	.advice {
		margin: 10px 0 0;
		font-family: var(--font-display);
		font-size: 24px;
		line-height: 1.2;
	}
	@media (max-width: 900px) {
		.caption {
			max-width: none;
			padding-top: 0;
			border-top: 0;
		}
		.product {
			display: inline;
		}
		.advice {
			font-size: 22px;
		}
	}
	@keyframes fade {
		from {
			opacity: 0;
			transform: translateY(10px);
		}
		to {
			opacity: 1;
			transform: none;
		}
	}
</style>

