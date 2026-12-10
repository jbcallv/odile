export const tiers = [
	{ key: 'free', name: 'Free', price: 'Yours now' },
	{ key: 'designed', name: 'Designed by our team', price: '$149' },
	{ key: 'consultation', name: 'Private consultation', price: '$399' }
];

export function formatPrice(cents) {
	return cents == null ? null : `$${(cents / 100).toFixed(cents % 100 ? 2 : 0)}`;
}
