export const lipsOuter = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185];
export const lipsInner = [78, 95, 88, 178, 87, 14, 317, 402, 318, 324, 308, 415, 310, 311, 312, 13, 82, 81, 80, 191];
export const leftLid = [33, 246, 161, 160, 159, 158, 157, 173, 133];
export const rightLid = [263, 466, 388, 387, 386, 385, 384, 398, 362];
export const leftBrowCenter = 105;
export const rightBrowCenter = 334;
export const leftLidCenter = 159;
export const rightLidCenter = 386;
export const leftCheek = 50;
export const rightCheek = 280;
export const leftFaceEdge = 234;
export const rightFaceEdge = 454;

export function pick(landmarks, indices) {
	return indices.map((index) => landmarks[index]);
}

export function distance(first, second) {
	return Math.hypot(first.x - second.x, first.y - second.y);
}

export function faceWidth(landmarks) {
	return distance(landmarks[leftFaceEdge], landmarks[rightFaceEdge]);
}

export function bounds(points) {
	const xs = points.map((point) => point.x);
	const ys = points.map((point) => point.y);
	const left = Math.min(...xs);
	const top = Math.min(...ys);
	return { left, top, width: Math.max(...xs) - left, height: Math.max(...ys) - top };
}

export function center(box) {
	return { x: box.left + box.width / 2, y: box.top + box.height / 2 };
}
