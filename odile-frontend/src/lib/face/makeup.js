import {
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

function tracePolygon(context, points) {
	context.moveTo(points[0].x, points[0].y);
	points.slice(1).forEach((point) => context.lineTo(point.x, point.y));
	context.closePath();
}

function withBlend(context, alpha, blur, draw) {
	context.save();
	context.globalCompositeOperation = 'multiply';
	context.globalAlpha = alpha;
	context.filter = `blur(${blur}px)`;
	draw();
	context.restore();
}

export function drawLips(context, landmarks, color) {
	const blur = faceWidth(landmarks) * 0.004;
	withBlend(context, 0.6, blur, () => {
		context.beginPath();
		tracePolygon(context, pick(landmarks, lipsOuter));
		tracePolygon(context, pick(landmarks, lipsInner));
		context.fillStyle = color;
		context.fill('evenodd');
	});
}

function blushGradient(context, point, radius, color) {
	const gradient = context.createRadialGradient(point.x, point.y, 0, point.x, point.y, radius);
	gradient.addColorStop(0, color);
	gradient.addColorStop(1, `${color}00`);
	return gradient;
}

export function drawBlush(context, landmarks, color) {
	const radius = faceWidth(landmarks) * 0.13;
	withBlend(context, 0.4, 0, () => {
		[landmarks[leftCheek], landmarks[rightCheek]].forEach((point) => {
			context.fillStyle = blushGradient(context, point, radius, color);
			context.fillRect(point.x - radius, point.y - radius, radius * 2, radius * 2);
		});
	});
}

function lidShape(lid, lift) {
	const raised = lid.map((point) => ({ x: point.x, y: point.y - lift })).reverse();
	return [...lid, ...raised];
}

export function drawEyeshadow(context, landmarks, color) {
	const blur = faceWidth(landmarks) * 0.012;
	const leftLift = distance(landmarks[leftLidCenter], landmarks[leftBrowCenter]) * 0.55;
	const rightLift = distance(landmarks[rightLidCenter], landmarks[rightBrowCenter]) * 0.55;
	withBlend(context, 0.45, blur, () => {
		context.beginPath();
		tracePolygon(context, lidShape(pick(landmarks, leftLid), leftLift));
		tracePolygon(context, lidShape(pick(landmarks, rightLid), rightLift));
		context.fillStyle = color;
		context.fill();
	});
}

export function applyLook(context, landmarks, colors) {
	drawEyeshadow(context, landmarks, colors.eyes);
	drawBlush(context, landmarks, colors.cheeks);
	drawLips(context, landmarks, colors.lips);
}
