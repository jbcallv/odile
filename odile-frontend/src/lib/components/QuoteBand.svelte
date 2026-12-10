<script>
	let { quote } = $props();
</script>

<section class="band">
	<div class="inner">
		<blockquote>&ldquo;{quote.text}&rdquo;</blockquote>
		<cite>{quote.source}</cite>
	</div>
</section>

<style>
	.band {
		margin-top: clamp(120px, 14vw, 220px);
		padding: clamp(120px, 12vw, 200px) 0;
		background: var(--night);
		color: var(--on-night);
	}
	.inner {
		max-width: 1440px;
		margin: 0 auto;
		padding: 0 clamp(24px, 5vw, 80px);
	}
	blockquote {
		margin: 0;
		max-width: 1060px;
		font-family: var(--font-display);
		font-size: clamp(34px, 4.4vw, 64px);
		line-height: 1.12;
	}
	cite {
		display: block;
		margin-top: 40px;
		font-style: normal;
		font-family: var(--font-mono);
		font-size: 10px;
		letter-spacing: 0.18em;
		text-transform: uppercase;
		color: #9c9893;
	}
</style>
