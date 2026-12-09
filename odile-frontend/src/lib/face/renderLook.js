import { applyLook } from '$lib/face/makeup.js';

export function drawLook(image, landmarks, colors) {
	const canvas = document.createElement('canvas');
	canvas.width = image.naturalWidth || image.width;
	canvas.height = image.naturalHeight || image.height;
	const context = canvas.getContext('2d');
	context.drawImage(image, 0, 0);
	if (landmarks) applyLook(context, landmarks, colors);
	return canvas;
}

export function cropToUrl(source, box, edge = 1400) {
	const [left, top, width, height] = box;
	const canvas = document.createElement('canvas');
	canvas.width = edge;
	canvas.height = Math.round((edge * height * source.height) / (width * source.width));
	canvas
		.getContext('2d')
		.drawImage(
			source,
			left * source.width,
			top * source.height,
			width * source.width,
			height * source.height,
			0,
			0,
			canvas.width,
			canvas.height
		);
	return canvas.toDataURL('image/jpeg', 0.92);
}
