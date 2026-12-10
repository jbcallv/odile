<script>
	import LegalPage from '$lib/components/LegalPage.svelte';
	import { terms } from '$lib/legal.js';
</script>

<LegalPage title="Terms of Service" sections={terms} />
