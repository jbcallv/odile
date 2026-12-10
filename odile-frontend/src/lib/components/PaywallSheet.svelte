<script>
	import Button from '$lib/components/Button.svelte';
	import TextLink from '$lib/components/TextLink.svelte';

	let { onclose } = $props();

	const features = [
		{ title: 'All three looks', detail: 'Soft glam, Night out and Full glam, designed for your face.', status: 'Included' },
		{ title: 'Your exact shade match', detail: 'Foundation and concealer matched across brands.', status: 'Coming soon' },
		{ title: 'Step-by-step on your face', detail: 'Every look broken into steps you can follow.', status: 'Coming soon' }
	];
</script>

<div class="scrim" role="presentation" onclick={onclose}></div>
<div class="sheet" role="dialog" aria-modal="true" aria-label="Unlock Odile">
	<span class="handle"></span>
	<span class="label">Odile, unlocked</span>
	<h2>Everything we know about <em>your face.</em></h2>
	<ul>
		{#each features as feature (feature.title)}
			<li>
				<span class="dot"></span>
				<span class="text"><span>{feature.title}</span><span class="detail">{feature.detail}</span></span>
				<span class="status">{feature.status}</span>
			</li>
		{/each}
	</ul>
	<p class="note">Included with any Odile plan.</p>
	<Button href="/app/tiers">See plans</Button>
	<div class="later"><TextLink onclick={onclose}>Maybe later</TextLink></div>
</div>

<style>
	.scrim {
		position: fixed;
		inset: 0;
		z-index: 20;
		background: rgba(20, 20, 20, 0.45);
		backdrop-filter: blur(4px);
		-webkit-backdrop-filter: blur(4px);
		animation: fade 0.4s var(--ease) both;
	}
	.sheet {
		position: fixed;
		left: 50%;
		bottom: 0;
		z-index: 21;
		width: min(440px, 100%);
		transform: translateX(-50%);
		box-sizing: border-box;
		padding: 14px 24px max(env(safe-area-inset-bottom), 32px);
		display: flex;
		flex-direction: column;
		gap: 16px;
		background: var(--paper);
		animation: rise 0.5s var(--ease) both;
	}
	.handle {
		align-self: center;
		width: 36px;
		height: 4px;
		border-radius: 2px;
		background: var(--hairline);
	}
	.label,
	.status,
	.detail {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	.detail {
		font-family: var(--font-sans);
		font-size: 14px;
		letter-spacing: 0;
		text-transform: none;
		line-height: 20px;
	}
	h2 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 30px;
		line-height: 1.1;
	}
	ul {
		list-style: none;
		margin: 0;
		padding: 0;
		border-top: 1px solid var(--hairline);
	}
	li {
		display: flex;
		align-items: flex-start;
		gap: 14px;
		padding: 14px 0;
		border-bottom: 1px solid var(--hairline);
	}
	.dot {
		width: 6px;
		height: 6px;
		margin-top: 10px;
		border-radius: 50%;
		background: var(--ink);
		flex: none;
	}
	.text {
		flex: 1;
		display: flex;
		flex-direction: column;
	}
	.status {
		margin-top: 4px;
		white-space: nowrap;
	}
	.note {
		margin: 0;
		font-size: 14px;
		color: var(--ink-muted);
	}
	.later {
		align-self: center;
	}
	@keyframes rise {
		from {
			transform: translate(-50%, 100%);
		}
		to {
			transform: translate(-50%, 0);
		}
	}
	@keyframes fade {
		from {
			opacity: 0;
		}
	}
</style>
