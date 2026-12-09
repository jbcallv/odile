import { bounds, center, faceWidth, leftCheek, leftLid, lipsOuter, pick, rightCheek, rightLid } from '$lib/face/regions.js';

function zoomFor(box, imageWidth, fill) {
	return Math.min(4, Math.max(1, (imageWidth * fill) / box.width));
}

function focusPoint(name, box, imageWidth, imageHeight, fill) {
	const point = center(box);
	return { name, x: point.x / imageWidth, y: point.y / imageHeight, zoom: zoomFor(box, imageWidth, fill) };
}

function cheeksBox(landmarks) {
	const radius = faceWidth(landmarks) * 0.13;
	const box = bounds([landmarks[leftCheek], landmarks[rightCheek]]);
	return { left: box.left - radius, top: box.top - radius, width: box.width + radius * 2, height: box.height + radius * 2 };
}

export function focusAreas(landmarks, imageWidth, imageHeight) {
	const whole = { name: 'face', x: 0.5, y: 0.5, zoom: 1 };
	return [
		whole,
		focusPoint('lips', bounds(pick(landmarks, lipsOuter)), imageWidth, imageHeight, 0.55),
		whole,
		focusPoint('eyes', bounds(pick(landmarks, [...leftLid, ...rightLid])), imageWidth, imageHeight, 0.8),
		whole,
		focusPoint('cheeks', cheeksBox(landmarks), imageWidth, imageHeight, 0.9)
	];
}
