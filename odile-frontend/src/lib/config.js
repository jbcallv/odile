import { PUBLIC_API_URL, PUBLIC_SUPABASE_PUBLISHABLE_KEY, PUBLIC_SUPABASE_URL } from '$env/static/public';

export const config = {
	apiUrl: PUBLIC_API_URL,
	supabaseUrl: PUBLIC_SUPABASE_URL,
	supabaseKey: PUBLIC_SUPABASE_PUBLISHABLE_KEY,
	selfieBucket: 'selfies',
	siteBucket: 'site',
	faceModelUrl:
		'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task',
	segmenterModelUrl:
		'https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite',
	visionWasmUrl: 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.3.0/wasm'
};
