import { siteLooks } from '$lib/looks.js';

const occasionByTitle = { Natural: 'natural', 'Night out': 'night_out', Baddie: 'baddie' };

export const lookChoices = siteLooks.map((look) => ({ ...look, occasion: occasionByTitle[look.title] }));
