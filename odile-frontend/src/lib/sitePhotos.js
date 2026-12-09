import { config } from '$lib/config.js';

export function brandPhotoUrl(name) {
	return `${config.supabaseUrl}/storage/v1/object/public/${config.siteBucket}/brand/${name}.jpg`;
}
