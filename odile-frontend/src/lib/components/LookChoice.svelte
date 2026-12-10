<script>
	import { brandPhotoUrl } from '$lib/sitePhotos.js';

	let { look, selected, onselect } = $props();
</script>

<button type="button" class="choice" class:selected onclick={onselect} aria-pressed={selected}>
	<img src={brandPhotoUrl(look.name, 640)} alt="" />
	<span class="text">
		<span class="title">{look.title}</span>
		<span class="detail">{look.text}</span>
	</span>
	<span class="radio"><span></span></span>
</button>

<style>
	.choice {
		display: flex;
		align-items: center;
		gap: 16px;
		width: 100%;
		padding: 12px;
		border: 1px solid var(--hairline);
		background: none;
		text-align: left;
		cursor: pointer;
		transition: border-color 0.4s var(--ease);
	}
	.selected {
		border-color: var(--ink);
	}
	img {
		width: 84px;
		height: 105px;
		object-fit: cover;
		flex: none;
	}
	.text {
		flex: 1;
		display: flex;
		flex-direction: column;
		gap: 4px;
	}
	.title {
		font-family: var(--font-display);
		font-size: 24px;
		line-height: 1.1;
	}
	.detail {
		font-size: 14px;
		line-height: 20px;
		color: var(--ink-muted);
	}
	.radio {
		width: 18px;
		height: 18px;
		flex: none;
		border: 1px solid var(--ink);
		border-radius: 50%;
		display: flex;
		align-items: center;
		justify-content: center;
	}
	.radio span {
		width: 10px;
		height: 10px;
		border-radius: 50%;
		background: var(--ink);
		transform: scale(0);
		transition: transform 0.3s var(--ease);
	}
	.selected .radio span {
		transform: scale(1);
	}
</style>
