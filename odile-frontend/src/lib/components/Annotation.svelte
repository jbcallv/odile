<script>
	let { x, y, feature, advice, product } = $props();
</script>

<div class="annotation" style:left="{x}%" style:top="{y}%">
	<span class="ring"></span>
	<span class="line"></span>
	<div class="label">
		<span class="feature">{feature}</span>
		<p class="advice">{advice}</p>
		<span class="product">{product}</span>
	</div>
</div>

<style>
	.annotation {
		position: absolute;
		width: 0;
		height: 0;
		pointer-events: none;
	}
	.ring {
		position: absolute;
		left: -9px;
		top: -9px;
		width: 18px;
		height: 18px;
		border: 1px solid var(--ink);
		border-radius: 50%;
		animation: ring 0.9s var(--ease) 1.2s both;
	}
	.line {
		position: absolute;
		right: 9px;
		top: 0;
		width: clamp(120px, 22vw, 360px);
		height: 1px;
		background: var(--ink);
		transform-origin: right;
		animation: draw 1s var(--ease) 1.6s both;
	}
	.label {
		position: absolute;
		right: calc(clamp(120px, 22vw, 360px) + 24px);
		top: 0;
		transform: translateY(-50%);
		width: min(300px, 30vw);
		color: var(--ink);
		animation: settle 1s var(--ease) 2.2s both;
	}
	.feature,
	.product {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
	}
	.advice {
		margin: 10px 0;
		font-family: var(--font-display);
		font-size: clamp(20px, 2vw, 30px);
		line-height: 1.15;
	}
	@keyframes ring {
		from {
			opacity: 0;
			transform: scale(2.4);
		}
		to {
			opacity: 1;
			transform: scale(1);
		}
	}
	@keyframes draw {
		from {
			transform: scaleX(0);
		}
		to {
			transform: scaleX(1);
		}
	}
	@keyframes settle {
		from {
			opacity: 0;
			transform: translate(-12px, -50%);
		}
		to {
			opacity: 1;
			transform: translate(0, -50%);
		}
	}
	@media (max-width: 720px) {
		.line,
		.label {
			display: none;
		}
	}
</style>
