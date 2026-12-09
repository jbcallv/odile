import { FilesetResolver, ImageSegmenter } from '@mediapipe/tasks-vision';
import { config } from '$lib/config.js';

let segmenterPromise = null;

async function createSegmenter() {
	const fileset = await FilesetResolver.forVisionTasks(config.visionWasmUrl);
	return ImageSegmenter.createFromOptions(fileset, {
		baseOptions: { modelAssetPath: config.segmenterModelUrl },
		runningMode: 'IMAGE',
		outputConfidenceMasks: true,
		outputCategoryMask: false
	});
}

function loadSegmenter() {
	segmenterPromise ??= createSegmenter();
	return segmenterPromise;
}

function backgroundMask(result) {
	return result.confidenceMasks[0].getAsFloat32Array();
}

function whiteOut(context, width, height, background) {
	const pixels = context.getImageData(0, 0, width, height);
	for (let index = 0; index < background.length; index += 1) {
		const keep = 1 - background[index];
		const offset = index * 4;
		pixels.data[offset] = pixels.data[offset] * keep + 255 * (1 - keep);
		pixels.data[offset + 1] = pixels.data[offset + 1] * keep + 255 * (1 - keep);
		pixels.data[offset + 2] = pixels.data[offset + 2] * keep + 255 * (1 - keep);
	}
	context.putImageData(pixels, 0, 0);
}

export async function onWhite(source) {
	const canvas = document.createElement('canvas');
	canvas.width = source.naturalWidth || source.width;
	canvas.height = source.naturalHeight || source.height;
	const context = canvas.getContext('2d', { willReadFrequently: true });
	context.drawImage(source, 0, 0);
	const segmenter = await loadSegmenter();
	const result = segmenter.segment(canvas);
	whiteOut(context, canvas.width, canvas.height, backgroundMask(result));
	result.close?.();
	return canvas;
}
