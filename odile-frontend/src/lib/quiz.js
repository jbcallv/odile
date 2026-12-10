export const questions = [
	{
		key: 'notice',
		prompt: 'What do you want people to notice first?',
		options: ['My eyes', 'My lips', 'My skin glow', 'My cheekbones']
	},
	{
		key: 'soften',
		prompt: 'Anything you would like to soften?',
		options: ['Dark circles', 'Redness or breakouts', 'Shine', 'Nothing'],
		multiple: true,
		none: 'Nothing'
	},
	{
		key: 'vibe',
		prompt: 'Which vibe feels most like you?',
		options: ['Clean girl', 'Soft glam', 'Sultry', 'Full glam']
	},
	{
		key: 'lip',
		prompt: 'Which lip do you love?',
		options: ['Glossy nude', 'Rosy pink', 'Red', 'Deep berry']
	},
	{
		key: 'never',
		prompt: 'Anything you never wear?',
		options: ['False lashes', 'Winged liner', 'Heavy contour', 'Glitter', 'None'],
		multiple: true,
		none: 'None'
	},
	{
		key: 'skin_type',
		prompt: 'How does your skin feel by midday?',
		options: ['Tight', 'Shiny in places', 'Shiny all over', 'Comfortable']
	},
	{
		key: 'budget',
		prompt: 'What do you usually spend on one product?',
		options: ['Under $20', '$20 to $40', '$40 to $60', 'Over $60']
	}
];

const firstLookByVibe = { 'Clean girl': 'soft_glam', 'Soft glam': 'soft_glam', Sultry: 'night_out', 'Full glam': 'full_glam' };

export function firstLook(quiz) {
	return firstLookByVibe[quiz?.vibe] ?? 'soft_glam';
}

export function toggled(selected, option, none) {
	if (option === none) return [none];
	const others = (selected ?? []).filter((item) => item !== none);
	return others.includes(option) ? others.filter((item) => item !== option) : [...others, option];
}

export function answered(question, answer) {
	return question.multiple ? (answer ?? []).length > 0 : Boolean(answer);
}
