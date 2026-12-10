import { accessToken } from '$lib/auth.js';
import { config } from '$lib/config.js';

async function request(path, options = {}) {
	const token = await accessToken();
	const response = await fetch(`${config.apiUrl}${path}`, {
		...options,
		headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}`, ...options.headers }
	});
	if (!response.ok) throw Object.assign(new Error(`Request failed: ${response.status}`), { status: response.status });
	return response.json();
}

export function createAnalysis(photoPaths, quiz) {
	return request('/analyses', { method: 'POST', body: JSON.stringify({ photo_paths: photoPaths, quiz }) });
}

export function fetchLatestAnalysis() {
	return request('/analyses/latest');
}

export function startCheckout(tier, analysisId, occasion = null) {
	return request('/checkout', { method: 'POST', body: JSON.stringify({ tier, analysis_id: analysisId, occasion }) });
}

export function fetchLatestOrder() {
	return request('/orders/latest');
}

export function requestRender(analysisId, occasion, retry = false) {
	return request('/renders', { method: 'POST', body: JSON.stringify({ analysis_id: analysisId, occasion, retry }) });
}

export function fetchLookAccess(analysisId) {
	return request(`/renders/${analysisId}`);
}

export function deleteAccount() {
	return request('/me', { method: 'DELETE' });
}
