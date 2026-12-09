import { FaceLandmarker, FilesetResolver } from '@mediapipe/tasks-vision';
import { config } from '$lib/config.js';

let landmarkerPromise = null;

async function createLandmarker() {
	const fileset = await FilesetResolver.forVisionTasks(config.visionWasmUrl);
	return FaceLandmarker.createFromOptions(fileset, {
		baseOptions: { modelAssetPath: config.faceModelUrl },
		runningMode: 'IMAGE',
		numFaces: 1
	});
}

export function loadLandmarker() {
	landmarkerPromise ??= createLandmarker();
	return landmarkerPromise;
}

function toPixels(points, width, height) {
	return points.map((point) => ({ x: point.x * width, y: point.y * height }));
}

export async function detectLandmarks(image) {
	const landmarker = await loadLandmarker();
	const result = landmarker.detect(image);
	const face = result.faceLandmarks[0];
	if (!face) return null;
	return toPixels(face, image.naturalWidth, image.naturalHeight);
}
