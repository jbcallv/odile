import { requestRenders } from '$lib/api.js';
import { onWhite } from '$lib/face/segmenter.js';
import { cropToUrl, drawLook } from '$lib/face/renderLook.js';
import { loadImage } from '$lib/images.js';

const regionOrder = ['lips', 'eyes', 'cheeks'];

async function whiteUrl(source) {
	const canvas = await onWhite(source).catch(() => null);
	return canvas ? canvas.toDataURL('image/jpeg', 0.92) : null;
}

function previewFrom(canvas, face) {
	return regionOrder.map((key) => ({ key, box: face.regions[key].box, url: cropToUrl(canvas, face.regions[key].box) }));
}

export async function barePreview(face) {
	const canvas = drawLook(face.image, null, null);
	return { fullUrl: (await whiteUrl(canvas)) ?? canvas.toDataURL('image/jpeg', 0.92), crops: previewFrom(canvas, face) };
}

export async function quickPreview(face, look) {
	const canvas = drawLook(face.image, face.landmarks, look.colors);
	return { fullUrl: (await whiteUrl(canvas)) ?? canvas.toDataURL('image/jpeg', 0.92), crops: previewFrom(canvas, face) };
}

function orderedCrops(renders, fallback) {
	return regionOrder.map((key) => {
		const render = renders.regions.find((region) => region.region === key);
		return render ? { key, box: render.box, url: render.url } : fallback.find((crop) => crop.key === key);
	});
}

export async function refinedPreview(analysisId, face, look, fallback) {
	const renders = await requestRenders(analysisId, look.occasion, face.regions);
	if (!renders.full_url) return null;
	const fullImage = await loadImage(renders.full_url);
	return { fullUrl: (await whiteUrl(fullImage)) ?? renders.full_url, crops: orderedCrops(renders, fallback.crops) };
}
