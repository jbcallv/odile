<script>
	import AppStoreButton from '$lib/components/AppStoreButton.svelte';
	import Wordmark from '$lib/components/Wordmark.svelte';

	const links = [
		{ href: '#how', label: 'How it works' },
		{ href: '#looks', label: 'Looks' },
		{ href: '#results', label: 'Results' },
		{ href: '#artists', label: 'Artists' },
		{ href: '#pricing', label: 'Pricing' },
		{ href: '#download', label: 'Download' }
	];

	let scrolled = $state(false);
</script>

<svelte:window onscroll={() => (scrolled = scrollY > 24)} />

<header class="site-header" class:scrolled>
	<div class="inner">
		<a href="/" aria-label="Odile home"><Wordmark size={21} /></a>
		<nav class="links">
			{#each links as link (link.href)}
				<a href={link.href}>{link.label}</a>
			{/each}
		</nav>
		<div class="actions">
			<a class="quiet" href="/app/sign-in">Sign in</a>
			<span class="store-wide"><AppStoreButton compact /></span>
			<span class="store-short"><AppStoreButton compact label="Get the app" /></span>
		</div>
	</div>
</header>

<style>
	.site-header {
		position: sticky;
		top: 0;
		z-index: 10;
		background: rgba(255, 255, 255, 0);
		border-bottom: 1px solid transparent;
		transition:
			background 0.5s var(--ease),
			border-color 0.5s var(--ease);
	}
	.site-header.scrolled {
		background: rgba(255, 255, 255, 0.86);
		backdrop-filter: blur(14px);
		-webkit-backdrop-filter: blur(14px);
		border-bottom-color: var(--hairline);
	}
	.inner {
		max-width: 1440px;
		margin: 0 auto;
		padding: 0 clamp(24px, 5vw, 80px);
		display: grid;
		grid-template-columns: 1fr auto 1fr;
		align-items: center;
		gap: 24px;
		height: 88px;
		font-size: 13px;
		letter-spacing: 0.02em;
	}
	a {
		text-decoration: none;
	}
	.links {
		display: flex;
		gap: 36px;
	}
	.links a,
	.quiet {
		position: relative;
		white-space: nowrap;
	}
	.links a::after,
	.quiet::after {
		content: '';
		position: absolute;
		left: 0;
		right: 0;
		bottom: -4px;
		height: 1px;
		background: currentColor;
		transform: scaleX(0);
		transform-origin: left;
		transition: transform 0.5s var(--ease);
	}
	.links a:hover::after,
	.quiet:hover::after {
		transform: scaleX(1);
	}
	.actions {
		justify-self: end;
		display: flex;
		align-items: center;
		gap: 28px;
	}
	.store-short {
		display: none;
	}
	@media (max-width: 1280px) {
		.links {
			gap: 22px;
		}
	}
	@media (max-width: 1140px) {
		.links,
		.quiet {
			display: none;
		}
		.inner {
			grid-template-columns: 1fr auto;
		}
	}
	@media (max-width: 560px) {
		.store-wide {
			display: none;
		}
		.store-short {
			display: inline;
		}
	}
</style>
