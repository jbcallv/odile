import { requestRender } from '$lib/api.js';
import { cropToUrl } from '$lib/face/renderLook.js';
import { prepareFace } from '$lib/face/prepareFace.js';

const regionOrder = ['lips', 'eyes', 'cheeks'];
const pollInterval = 4000;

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

function wait(milliseconds) {
	return new Promise((resolve) => setTimeout(resolve, milliseconds));
}

async function finishedRender(analysisId, occasion, retry, isActive) {
	let render = await requestRender(analysisId, occasion, retry);
	while (render.status === 'pending' && isActive()) {
		await wait(pollInterval);
		render = await requestRender(analysisId, occasion);
	}
	return render;
}

async function cropsOf(fullUrl) {
	const madeUp = await prepareFace(fullUrl);
	if (!madeUp) return [];
	return previewFrom(toCanvas(madeUp.image), madeUp);
}

export async function lookPreview(analysisId, look, { retry = false, isActive = () => true, onCrops = () => {} } = {}) {
	const render = await finishedRender(analysisId, look.occasion, retry, isActive);
	if (render.status === 'busy') throw Object.assign(new Error('Busy'), { busy: true });
	if (render.status !== 'done' || !render.full_url) return null;
	cropsOf(render.full_url)
		.then((crops) => onCrops(crops, render.full_url))
		.catch(() => onCrops([], null));
	return {
		fullUrl: render.display_url ?? render.full_url,
		beforeUrl: render.portrait_url,
		products: render.products ?? [],
		crops: []
	};
}
