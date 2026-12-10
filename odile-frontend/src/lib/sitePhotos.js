import { config } from '$lib/config.js';

const base = () => `${config.supabaseUrl}/storage/v1/object/public/${config.siteBucket}/brand`;

export function brandPhotoUrl(name, width = 1280) {
	return `${base()}/w${width}/${name}.jpg`;
}

export function brandPhotoSrcset(name) {
	return `${brandPhotoUrl(name, 640)} 640w, ${brandPhotoUrl(name, 1280)} 1280w`;
}
