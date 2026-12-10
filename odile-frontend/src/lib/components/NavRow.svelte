<script>
	let { href, title, detail = '' } = $props();
</script>

<a class="row" {href}>
	<span class="text"><span>{title}</span>{#if detail}<span class="detail">{detail}</span>{/if}</span>
	<span class="chevron" aria-hidden="true">›</span>
</a>

<style>
	.row {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 16px;
		padding: 18px 0;
		border-bottom: 1px solid var(--hairline);
		text-decoration: none;
	}
	.text {
		display: flex;
		flex-direction: column;
		gap: 2px;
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
