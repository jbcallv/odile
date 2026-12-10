<script>
	let { url, alt } = $props();

	let loaded = $state(false);
</script>

<div class="frame">
	{#if url}<img src={url} {alt} class:loaded onload={() => (loaded = true)} />{/if}
	{#if !loaded}<span class="note">Preparing your portrait</span>{/if}
</div>

<style>
	.frame {
		position: relative;
		width: 100%;
		aspect-ratio: 3 / 4;
		max-height: 56dvh;
		overflow: hidden;
		background: linear-gradient(110deg, var(--photo-ground) 40%, var(--paper-warm) 50%, var(--photo-ground) 60%);
		background-size: 300% 100%;
		animation: sheen 2.4s ease-in-out infinite;
	}
	img {
		width: 100%;
		height: 100%;
		object-fit: cover;
		opacity: 0;
		transition: opacity 1.2s var(--ease);
	}
	.loaded {
		opacity: 1;
	}
	.note {
		position: absolute;
		left: 50%;
		bottom: 20px;
		transform: translateX(-50%);
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
		white-space: nowrap;
	}
	@keyframes sheen {
		from {
			background-position: 100% 0;
		}
		to {
			background-position: 0 0;
		}
	}
</style>
