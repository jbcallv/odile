import { PUBLIC_API_URL, PUBLIC_SUPABASE_PUBLISHABLE_KEY, PUBLIC_SUPABASE_URL } from '$env/static/public';

export const config = {
	oauthProviders: [],
	contactEmail: 'sales@eximotech.com',
	instagramUrl: 'https://www.instagram.com/hello.odile/',
	legalUpdated: 'December 10, 2026',
	apiUrl: PUBLIC_API_URL,
	supabaseUrl: PUBLIC_SUPABASE_URL,
	supabaseKey: PUBLIC_SUPABASE_PUBLISHABLE_KEY,
	selfieBucket: 'selfies',
	siteBucket: 'site',
	faceModelUrl:
		'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task',
	visionWasmUrl: 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.3.0/wasm'
};
