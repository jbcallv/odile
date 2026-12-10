function purchased(access) {
	return access?.purchased ?? [];
}

function freeUsed(access) {
	return access.unlocked.filter((item) => !purchased(access).includes(item));
}

export function isLocked(access, occasion) {
	if (!access || access.paid || access.unlocked.includes(occasion) || purchased(access).includes(occasion)) return false;
	return freeUsed(access).length >= access.free_looks;
}

export function needsChoice(access) {
	return Boolean(access) && !access.paid && freeUsed(access).length === 0;
}
