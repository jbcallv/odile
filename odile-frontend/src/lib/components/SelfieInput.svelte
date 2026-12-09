<script>
	let { label, onselect } = $props();

	function handleChange(event) {
		const file = event.currentTarget.files?.[0];
		if (file) onselect(file);
	}
</script>

<label class="selfie">
	<input type="file" accept="image/*" capture="user" onchange={handleChange} />
	<span>{label}</span>
</label>

<style>
	.selfie {
		display: flex;
		align-items: center;
		justify-content: center;
		height: 52px;
		border: 1px solid var(--ink);
		font-weight: 500;
		font-size: 12px;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		cursor: pointer;
	}
	input {
		position: absolute;
		width: 1px;
		height: 1px;
		opacity: 0;
	}
</style>
