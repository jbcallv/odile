import { fetchLookAccess } from '$lib/api.js';

const pollInterval = 4000;
const attempts = 30;

function wait(milliseconds) {
	return new Promise((resolve) => setTimeout(resolve, milliseconds));
}

export async function waitForPortrait(analysisId, isActive = () => true) {
	for (let attempt = 0; attempt < attempts && isActive(); attempt += 1) {
		const access = await fetchLookAccess(analysisId).catch(() => null);
		if (access?.portrait_url) return access.portrait_url;
		await wait(pollInterval);
	}
	return null;
}
