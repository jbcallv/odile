export function loadImage(source) {
	return new Promise((resolve, reject) => {
		const image = new Image();
		image.crossOrigin = 'anonymous';
		image.onload = () => resolve(image);
		image.onerror = reject;
		image.src = source;
	});
}

function fittedSize(width, height, maxSize) {
	const scale = Math.min(1, maxSize / Math.max(width, height));
	return { width: Math.round(width * scale), height: Math.round(height * scale) };
}

export async function resizeImage(file, maxSize = 1600) {
	const url = URL.createObjectURL(file);
	const image = await loadImage(url);
	URL.revokeObjectURL(url);
	const size = fittedSize(image.naturalWidth, image.naturalHeight, maxSize);
	const canvas = document.createElement('canvas');
	canvas.width = size.width;
	canvas.height = size.height;
	canvas.getContext('2d').drawImage(image, 0, 0, size.width, size.height);
	return new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', 0.9));
}
