export function startRotation(count, interval, onTick) {
	const timer = setInterval(() => onTick(), interval);
	return () => clearInterval(timer);
}

export function nextIndex(index, count) {
	return (index + 1) % count;
}
