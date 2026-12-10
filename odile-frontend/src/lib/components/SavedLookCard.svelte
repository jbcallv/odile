<script>
	import LockIcon from '$lib/components/LockIcon.svelte';

	let { label, photoUrl, locked, href } = $props();
</script>

<a class="card" {href}>
	<span class="photo">
		{#if photoUrl}<img src={photoUrl} alt="{label} look" class:blurred={locked} />{/if}
		{#if locked}<span class="badge"><LockIcon /></span>{/if}
	</span>
	<span class="title">{label}</span>
	<span class="state">{locked ? 'Locked' : 'Yours'}</span>
</a>

<style>
	.card {
		flex: none;
		width: 148px;
		display: flex;
		flex-direction: column;
		gap: 8px;
		text-decoration: none;
	}
	.photo {
		position: relative;
		width: 148px;
		height: 185px;
		overflow: hidden;
		background: var(--photo-ground);
	}
	img {
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.blurred {
		filter: blur(14px) saturate(0.8);
		transform: scale(1.15);
	}
	.badge {
		position: absolute;
		left: 50%;
		top: 50%;
		width: 40px;
		height: 40px;
		margin: -20px 0 0 -20px;
		border-radius: 50%;
		background: rgba(255, 255, 255, 0.86);
		display: flex;
		align-items: center;
		justify-content: center;
	}
	.title {
		font-family: var(--font-display);
		font-size: 20px;
	}
	.state {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
</style>
