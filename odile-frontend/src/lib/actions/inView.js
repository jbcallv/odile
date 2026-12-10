export function inView(node, threshold = 0.2) {
	const observer = new IntersectionObserver(
		([entry]) => {
			if (entry.isIntersecting) {
				node.classList.add('in-view');
				observer.disconnect();
			}
		},
		{ threshold }
	);
	observer.observe(node);
	return { destroy: () => observer.disconnect() };
}
