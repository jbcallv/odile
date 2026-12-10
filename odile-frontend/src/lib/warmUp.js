import { config } from '$lib/config.js';

export function warmUpServer() {
	fetch(`${config.apiUrl}/health`, { mode: 'cors' }).catch(() => {});
}
