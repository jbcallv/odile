import { goto } from '$app/navigation';
import { supabase } from '$lib/supabase.js';

const afterSignInPath = '/app/quiz';

function redirectUrl() {
	return `${window.location.origin}${afterSignInPath}`;
}

export function signInWithProvider(provider) {
	return supabase.auth.signInWithOAuth({ provider, options: { redirectTo: redirectUrl() } });
}

export function signInWithEmail(email) {
	return supabase.auth.signInWithOtp({ email, options: { emailRedirectTo: redirectUrl() } });
}

export async function currentUser() {
	const { data } = await supabase.auth.getSession();
	return data.session?.user ?? null;
}

export async function accessToken() {
	const { data } = await supabase.auth.getSession();
	return data.session?.access_token ?? null;
}

export async function requireUser() {
	const user = await currentUser();
	if (!user) await goto('/app/sign-in');
	return user;
}

export function signOut() {
	return supabase.auth.signOut();
}
