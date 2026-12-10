export function isLocked(access, occasion) {
	if (!access || access.paid || access.unlocked.includes(occasion)) return false;
	return access.unlocked.length >= access.free_looks;
}

export function needsChoice(access) {
	return Boolean(access) && !access.paid && access.unlocked.length === 0;
}
