const occasionLabels = {
	soft_glam: 'Soft glam',
	night_out: 'Night out',
	full_glam: 'Full glam'
};

const legacyOccasions = { natural: 'soft_glam', everyday: 'soft_glam', evening: 'night_out', baddie: 'full_glam', editorial: 'full_glam' };

export function currentOccasion(occasion) {
	return legacyOccasions[occasion] ?? occasion;
}

export function occasionLabel(occasion) {
	return occasionLabels[currentOccasion(occasion)] ?? occasion;
}
