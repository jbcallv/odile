import { get } from 'svelte/store';
import { fetchLatestAnalysis } from '$lib/api.js';
import { analysis } from '$lib/stores.js';

export async function loadAnalysis() {
	const cached = get(analysis);
	if (cached) return cached;
	try {
		const latest = await fetchLatestAnalysis();
		analysis.set(latest);
		return latest;
	} catch {
		return null;
	}
}
