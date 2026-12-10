<script>
	import Button from '$lib/components/Button.svelte';

	let { photoUrl, label, description, onunlock } = $props();
</script>

<div class="locked">
	{#if photoUrl}<img src={photoUrl} alt="" />{/if}
	<div class="veil">
		<span class="label">Designed for your face</span>
		<h2>Unlock your <em>{label}</em> look.</h2>
		<p>{description}</p>
		<Button onclick={onunlock}>Unlock {label}</Button>
	</div>
</div>

<style>
	.locked {
		position: relative;
		aspect-ratio: 3 / 4;
		overflow: hidden;
		background: var(--photo-ground);
	}
	img {
		width: 100%;
		height: 100%;
		object-fit: cover;
		filter: blur(22px) saturate(0.85);
		transform: scale(1.2);
	}
	.veil {
		position: absolute;
		inset: 0;
		display: flex;
		flex-direction: column;
		align-items: stretch;
		justify-content: center;
		gap: 16px;
		padding: 32px;
		text-align: center;
		background: rgba(255, 255, 255, 0.45);
	}
	.label {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
	}
	h2 {
		margin: 0;
		font-family: var(--font-display);
		font-weight: 400;
		font-size: 32px;
		line-height: 1.1;
	}
	p {
		margin: 0 0 8px;
		font-size: 15px;
		line-height: 22px;
	}
</style>
