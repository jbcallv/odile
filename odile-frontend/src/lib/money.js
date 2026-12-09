export const tiers = [
	{ key: 'free', name: 'Free', price: 'Yours now' },
	{ key: 'designed', name: 'Designed by our team', price: '$59' },
	{ key: 'consultation', name: 'Private consultation', price: '$149' }
];

export function formatPrice(cents) {
	return cents == null ? null : `$${(cents / 100).toFixed(0)}`;
}
