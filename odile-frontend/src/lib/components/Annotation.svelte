<script>
	import { leaderLine } from '$lib/leader.js';

	let { focus, tag, feature, product } = $props();

	let line = $derived(leaderLine(focus, tag));
	let tagOnLeft = $derived(tag.x < focus.x);
</script>

<div class="layer">
	<span class="ring" style:left="{focus.x}%" style:top="{focus.y}%"></span>
	<span
		class="line"
		style:left="{focus.x}%"
		style:top="{focus.y}%"
		style:--length="{line.length}cqw"
		style:--angle="{line.angle}deg"
	></span>
	<span class="drop" style:left="{focus.x}%" style:top="{focus.y}%"></span>
	<div class="tag" class:flip={tagOnLeft} style:left="{tag.x}%" style:top="{tag.y}%">
		<span class="feature">{feature}</span>
		<span class="product">{product}</span>
	</div>
</div>

<style>
	.layer {
		position: absolute;
		inset: 0;
		pointer-events: none;
	}
	.ring {
		position: absolute;
		width: 20px;
		height: 20px;
		margin: -10px 0 0 -10px;
		border: 1px solid #fff;
		border-radius: 50%;
		background: rgba(255, 255, 255, 0.16);
		box-shadow: 0 0 0 6px rgba(255, 255, 255, 0.14);
		animation: ring 0.9s var(--ease) 1.1s both;
	}
	.line {
		position: absolute;
		width: calc(var(--length) - 10px);
		height: 1px;
		background: #fff;
		transform-origin: left center;
		animation: draw 0.9s var(--ease) 1.5s both;
	}
	.tag {
		position: absolute;
		display: flex;
		flex-direction: column;
		gap: 3px;
		padding: 10px 14px;
		white-space: nowrap;
		color: var(--ink);
		background: rgba(255, 255, 255, 0.82);
		backdrop-filter: blur(12px);
		-webkit-backdrop-filter: blur(12px);
		transform: translate(0, -50%);
		animation: settle 0.8s var(--ease) 2.1s both;
	}
	.tag.flip {
		transform: translate(-100%, -50%);
	}
	.feature {
		font-family: var(--font-mono);
		font-size: 9px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	.product {
		font-family: var(--font-display);
		font-size: 15px;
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
			transform: rotate(var(--angle)) translateX(10px) scaleX(0);
		}
		to {
			transform: rotate(var(--angle)) translateX(10px) scaleX(1);
		}
	}
	@keyframes settle {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}
	.drop {
		display: none;
	}
	@media (max-width: 900px) {
		.line,
		.tag {
			display: none;
		}
		.drop {
			display: block;
			position: absolute;
			bottom: 0;
			width: 1px;
			margin-top: 10px;
			background: #fff;
			transform-origin: top;
			animation: fall 0.9s var(--ease) 1.5s both;
		}
	}
	@keyframes fall {
		from {
			transform: scaleY(0);
		}
		to {
			transform: scaleY(1);
		}
	}
</style>
