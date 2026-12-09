export function reveal(node, delay = 0) {
	node.style.transitionDelay = `${delay}ms`;
	const observer = new IntersectionObserver(
		([entry]) => {
			if (entry.isIntersecting) {
				node.classList.add('revealed');
				observer.disconnect();
			}
		},
		{ threshold: 0.12 }
	);
	observer.observe(node);
	return { destroy: () => observer.disconnect() };
}
