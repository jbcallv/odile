<script>
	import Headline from '$lib/components/Headline.svelte';
	import Lead from '$lib/components/Lead.svelte';
	import SmallLabel from '$lib/components/SmallLabel.svelte';

	let { finding } = $props();
</script>

<SmallLabel>{finding.label}</SmallLabel>
<Headline size={44}>{finding.value}</Headline>
<Lead>{finding.note}</Lead>
