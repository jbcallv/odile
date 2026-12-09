export function openFrontCamera() {
	return navigator.mediaDevices.getUserMedia({
		video: { facingMode: 'user', width: { ideal: 1600 }, height: { ideal: 2000 } },
		audio: false
	});
}

export function stopCamera(stream) {
	stream?.getTracks().forEach((track) => track.stop());
}

export function captureFrame(video) {
	const canvas = document.createElement('canvas');
	canvas.width = video.videoWidth;
	canvas.height = video.videoHeight;
	canvas.getContext('2d').drawImage(video, 0, 0);
	return new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', 0.92));
}
