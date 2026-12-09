import { config } from '$lib/config.js';
import { supabase } from '$lib/supabase.js';

function selfiePath(userId, angle) {
	return `${userId}/${Date.now()}-${angle}.jpg`;
}

export async function uploadSelfie(userId, angle, blob) {
	const path = selfiePath(userId, angle);
	const { error } = await supabase.storage
		.from(config.selfieBucket)
		.upload(path, blob, { contentType: 'image/jpeg' });
	if (error) throw error;
	return path;
}

export async function selfieUrl(path) {
	const { data, error } = await supabase.storage.from(config.selfieBucket).createSignedUrl(path, 3600);
	if (error) throw error;
	return data.signedUrl;
}
