import {
	bounds,
	distance,
	faceWidth,
	leftBrowCenter,
	leftCheek,
	leftLid,
	leftLidCenter,
	lipsInner,
	lipsOuter,
	pick,
	rightBrowCenter,
	rightCheek,
	rightLid,
	rightLidCenter
} from '$lib/face/regions.js';

const cropPadding = { lips: 0.9, eyes: 0.35, cheeks: 0.15 };
const circleSteps = 24;

function clamp(value, min, max) {
	return Math.min(max, Math.max(min, value));
}

function normalize(points, width, height) {
	return points.map((point) => [point.x / width, point.y / height]);
}

function cropBox(points, width, height, padding) {
	const box = bounds(points);
	const size = clamp(Math.max(box.width / width, box.height / height) * (1 + padding), 0.12, 1);
	const left = clamp((box.left + box.width / 2) / width - size / 2, 0, 1 - size);
	const top = clamp((box.top + box.height / 2) / height - size / 2, 0, 1 - size);
	return [left, top, size, size];
}

function circle(center, radius) {
	return Array.from({ length: circleSteps }, (_, step) => {
		const angle = (step / circleSteps) * Math.PI * 2;
		return { x: center.x + Math.cos(angle) * radius, y: center.y + Math.sin(angle) * radius };
	});
}

function lidShape(lid, lift) {
	const raised = lid.map((point) => ({ x: point.x, y: point.y - lift })).reverse();
	return [...lid, ...raised];
}

function lipsGeometry(landmarks, width, height) {
	const outer = pick(landmarks, lipsOuter);
	return {
		box: cropBox(outer, width, height, cropPadding.lips),
		masks: [normalize(outer, width, height)],
		holes: [normalize(pick(landmarks, lipsInner), width, height)]
	};
}

function eyesGeometry(landmarks, width, height) {
	const left = lidShape(pick(landmarks, leftLid), distance(landmarks[leftLidCenter], landmarks[leftBrowCenter]) * 0.55);
	const right = lidShape(pick(landmarks, rightLid), distance(landmarks[rightLidCenter], landmarks[rightBrowCenter]) * 0.55);
	return {
		box: cropBox([...left, ...right], width, height, cropPadding.eyes),
		masks: [normalize(left, width, height), normalize(right, width, height)],
		holes: []
	};
}

function cheeksGeometry(landmarks, width, height) {
	const radius = faceWidth(landmarks) * 0.13;
	const left = circle(landmarks[leftCheek], radius);
	const right = circle(landmarks[rightCheek], radius);
	return {
		box: cropBox([...left, ...right], width, height, cropPadding.cheeks),
		masks: [normalize(left, width, height), normalize(right, width, height)],
		holes: []
	};
}

export function lookRegions(landmarks, width, height) {
	return {
		lips: lipsGeometry(landmarks, width, height),
		eyes: eyesGeometry(landmarks, width, height),
		cheeks: cheeksGeometry(landmarks, width, height)
	};
}
