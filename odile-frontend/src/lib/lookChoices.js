import { siteLooks } from '$lib/looks.js';

const occasionByTitle = { 'Soft glam': 'soft_glam', 'Night out': 'night_out', 'Full glam': 'full_glam' };

export const lookChoices = siteLooks.map((look) => ({ ...look, occasion: occasionByTitle[look.title] }));
