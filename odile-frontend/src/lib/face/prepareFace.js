import { lookRegions } from '$lib/face/geometry.js';
import { detectLandmarks } from '$lib/face/landmarker.js';
import { loadImage } from '$lib/images.js';

export async function prepareFace(photoUrl) {
	const image = await loadImage(photoUrl);
	const landmarks = await detectLandmarks(image);
	if (!landmarks) return null;
	return { image, landmarks, regions: lookRegions(landmarks, image.naturalWidth, image.naturalHeight) };
}
