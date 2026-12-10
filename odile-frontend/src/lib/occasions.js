const occasionLabels = {
	natural: 'Natural',
	night_out: 'Night out',
	baddie: 'Baddie',
	everyday: 'Everyday',
	evening: 'Evening',
	editorial: 'Editorial'
};

export function occasionLabel(occasion) {
	return occasionLabels[occasion] ?? occasion;
}
