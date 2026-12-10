<script>
	import LockIcon from '$lib/components/LockIcon.svelte';

	let { title, detail, onclick } = $props();
</script>

<button type="button" class="row" {onclick}>
	<span class="text">
		<span class="title">{title}<LockIcon /></span>
		<span class="detail">{detail}</span>
	</span>
	<span class="chevron" aria-hidden="true">›</span>
</button>

<style>
	.row {
		width: 100%;
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 16px;
		padding: 18px 0;
		border: 0;
		border-bottom: 1px solid var(--hairline);
		background: none;
		text-align: left;
		cursor: pointer;
	}
	.text {
		display: flex;
		flex-direction: column;
		gap: 2px;
	}
	.title {
		display: flex;
		align-items: center;
		gap: 8px;
		font-size: 16px;
	}
	.detail {
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: var(--ink-muted);
	}
	.chevron {
		font-size: 22px;
		color: var(--ink-muted);
	}
</style>
