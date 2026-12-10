import { requestRenders } from '$lib/api.js';
import { cropToUrl } from '$lib/face/renderLook.js';
import { prepareFace } from '$lib/face/prepareFace.js';
import { loadImage } from '$lib/images.js';

const regionOrder = ['lips', 'eyes', 'cheeks'];

function toCanvas(image) {
	const canvas = document.createElement('canvas');
	canvas.width = image.naturalWidth || image.width;
	canvas.height = image.naturalHeight || image.height;
	canvas.getContext('2d').drawImage(image, 0, 0);
	return canvas;
}

function previewFrom(canvas, face) {
	return regionOrder.map((key) => ({ key, box: face.regions[key].box, url: cropToUrl(canvas, face.regions[key].box) }));
}

export async function refinedPreview(analysisId, face, look) {
	const renders = await requestRenders(analysisId, look.occasion, face.regions);
	if (!renders.full_url) return null;
	const madeUp = await prepareFace(renders.full_url);
	const source = toCanvas(madeUp?.image ?? (await loadImage(renders.full_url)));
	const fullUrl = source.toDataURL('image/jpeg', 0.92);
	return { fullUrl, crops: madeUp ? previewFrom(source, madeUp) : [] };
}
