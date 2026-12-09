function prefersStill() {
	return matchMedia('(prefers-reduced-motion: reduce)').matches;
}

export function parallax(node, speed = 0.08) {
	if (prefersStill()) return;
	let frame = null;

	function update() {
		const rect = node.getBoundingClientRect();
		const distance = rect.top + rect.height / 2 - innerHeight / 2;
		node.style.transform = `translate3d(0, ${distance * -speed}px, 0) scale(1.12)`;
		frame = null;
	}

	function schedule() {
		frame ??= requestAnimationFrame(update);
	}

	update();
	addEventListener('scroll', schedule, { passive: true });
	return {
		destroy() {
			removeEventListener('scroll', schedule);
			if (frame) cancelAnimationFrame(frame);
		}
	};
}
