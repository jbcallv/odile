<script>
	import Wordmark from '$lib/components/Wordmark.svelte';
</script>

<header class="site-header">
	<a href="/" aria-label="Odile home"><Wordmark size={40} /></a>
	<nav class="links">
		<a href="#how">How it works</a>
		<a href="#designed">Our artists</a>
		<a href="#pricing">Pricing</a>
	</nav>
	<a href="/app">Begin</a>
</header>

<style>
	.site-header {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 24px;
		height: 96px;
		font-size: 14px;
	}
	a {
		text-decoration: none;
	}
	.links {
		display: flex;
		gap: 40px;
	}
	@media (max-width: 720px) {
		.links {
			display: none;
		}
	}
</style>
