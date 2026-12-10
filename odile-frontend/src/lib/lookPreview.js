import { requestRenders } from '$lib/api.js';
import { onWhite } from '$lib/face/segmenter.js';
import { cropToUrl } from '$lib/face/renderLook.js';
import { prepareFace } from '$lib/face/prepareFace.js';
import { loadImage } from '$lib/images.js';

const regionOrder = ['lips', 'eyes', 'cheeks'];

async function whiteCanvas(source) {
	return (await onWhite(source).catch(() => null)) ?? source;
}

function previewFrom(canvas, face) {
	return regionOrder.map((key) => ({ key, box: face.regions[key].box, url: cropToUrl(canvas, face.regions[key].box) }));
}

export async function refinedPreview(analysisId, face, look) {
	const renders = await requestRenders(analysisId, look.occasion, face.regions);
	if (!renders.full_url) return null;
	const madeUp = await prepareFace(renders.full_url);
	const source = await whiteCanvas(madeUp?.image ?? (await loadImage(renders.full_url)));
	const fullUrl = source.toDataURL ? source.toDataURL('image/jpeg', 0.92) : renders.full_url;
	return { fullUrl, crops: madeUp ? previewFrom(source, madeUp) : [] };
}
