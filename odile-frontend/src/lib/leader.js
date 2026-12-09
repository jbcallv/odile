const FRAME_RATIO = 1.25;

export function leaderLine(from, to) {
	const dx = to.x - from.x;
	const dy = (to.y - from.y) * FRAME_RATIO;
	return {
		length: Math.hypot(dx, dy),
		angle: (Math.atan2(dy, dx) * 180) / Math.PI
	};
}
