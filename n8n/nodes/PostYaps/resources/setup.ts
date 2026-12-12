import type { INodeProperties } from 'n8n-workflow';
import { omitEmpty, operationField, showFor, splitIds, withBodyDefaults } from '../shared';

const show = showFor('setup');

export const setupDescription: INodeProperties[] = [
	operationField(
		'setup',
		[
			{
				name: 'Get',
				value: 'get',
				action: 'Get the setup steps',
				description:
					'Setup steps, the next step and who must do it, plan state, and the accounts connected and available',
				routing: { request: { method: 'GET', url: '/setup' } },
			},
			{
				name: 'Get Connect Link',
				value: 'getConnectLink',
				action: 'Get a link for connecting accounts',
				description:
					'One link that takes the workspace owner through connecting up to 8 networks. The owner approves each one.',
				routing: { request: { method: 'GET', url: '/setup/connect' } },
			},
			{
				name: 'Read Brand From Website',
				value: 'readBrand',
				action: 'Read brand details from a website',
				description:
					'Read a public website for brand name, description, colours, logo and linked accounts. Saves nothing.',
				routing: { request: { method: 'GET', url: '/onboarding/brand' } },
			},
			{
				name: 'Save Answers',
				value: 'saveAnswers',
				action: 'Save how the user wants to use Post Yaps',
				description: 'Merge setup answers into the saved ones. Never publishes.',
				routing: {
					request: { method: 'PUT', url: '/onboarding' },
					send: { preSend: [withBodyDefaults({ answers: {} })] },
				},
			},
		],
		'get',
	),

	// Get Connect Link
	{
		displayName: 'Networks',
		name: 'platforms',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'tiktok,instagram',
		displayOptions: show(['getConnectLink']),
		description: 'Comma-separated networks to connect, up to 8',
		routing: { send: { type: 'query', property: 'platforms' } },
	},
	{
		displayName: 'Bluesky Handle',
		name: 'handle',
		type: 'string',
		default: '',
		displayOptions: show(['getConnectLink']),
		description: 'Filled in for the owner when connecting Bluesky',
		routing: { send: { type: 'query', property: 'handle', value: omitEmpty } },
	},

	// Read Brand From Website
	{
		displayName: 'Website URL',
		name: 'url',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'https://example.com',
		displayOptions: show(['readBrand']),
		routing: { send: { type: 'query', property: 'url' } },
	},

	// Save Answers
	{
		displayName: 'Answers',
		name: 'answers',
		type: 'collection',
		placeholder: 'Add Answer',
		default: {},
		displayOptions: show(['saveAnswers']),
		options: [
			{
				displayName: 'About',
				name: 'about',
				type: 'string',
				default: '',
				description: 'A short description of what the user posts about, up to 120 characters',
				routing: { send: { type: 'body', property: 'answers.about' } },
			},
			{
				displayName: 'Brand Description',
				name: 'brandDescription',
				type: 'string',
				default: '',
				routing: { send: { type: 'body', property: 'answers.brand.description' } },
			},
			{
				displayName: 'Brand Name',
				name: 'brandName',
				type: 'string',
				default: '',
				routing: { send: { type: 'body', property: 'answers.brand.name' } },
			},
			{
				displayName: 'Brand Palette',
				name: 'brandPalette',
				type: 'string',
				default: '',
				placeholder: '#1d4ed8,#f97316',
				description: 'Up to 5 comma-separated hex colours',
				routing: { send: { type: 'body', property: 'answers.brand.colors', value: splitIds } },
			},
			{
				displayName: 'Brand Voice',
				name: 'brandVoice',
				type: 'options',
				options: [
					{ name: 'Bold', value: 'bold' },
					{ name: 'Expert', value: 'expert' },
					{ name: 'Plain', value: 'plain' },
					{ name: 'Playful', value: 'playful' },
					{ name: 'Warm', value: 'warm' },
				],
				default: 'warm',
				routing: { send: { type: 'body', property: 'answers.brand.voice' } },
			},
			{
				displayName: 'Brand Website',
				name: 'brandWebsite',
				type: 'string',
				default: '',
				routing: { send: { type: 'body', property: 'answers.brand.website' } },
			},
			{
				displayName: 'Cadence',
				name: 'cadence',
				type: 'options',
				options: [
					{ name: 'Daily', value: 'daily' },
					{ name: 'Several a Day', value: 'multi' },
					{ name: 'High Volume', value: 'volume' },
					{ name: 'Weekly', value: 'weekly' },
				],
				default: 'weekly',
				routing: { send: { type: 'body', property: 'answers.cadence' } },
			},
			{
				displayName: 'Goal',
				name: 'goal',
				type: 'options',
				options: [
					{ name: 'Automate', value: 'automate' },
					{ name: 'Consistency', value: 'consistency' },
					{ name: 'Customers', value: 'customers' },
					{ name: 'Grow an Audience', value: 'audience' },
					{ name: 'Save Time', value: 'time' },
				],
				default: 'audience',
				routing: { send: { type: 'body', property: 'answers.goal' } },
			},
			{
				displayName: 'Mode',
				name: 'mode',
				type: 'options',
				options: [
					{ name: 'Agent', value: 'agent' },
					{ name: 'App', value: 'app' },
					{ name: 'Both', value: 'both' },
				],
				default: 'agent',
				description: 'Whether the user will post through an agent, the app, or both',
				routing: { send: { type: 'body', property: 'answers.mode' } },
			},
			{
				displayName: 'Networks',
				name: 'networks',
				type: 'string',
				default: '',
				placeholder: 'tiktok,instagram',
				description: 'Comma-separated networks the user wants to post to',
				routing: { send: { type: 'body', property: 'answers.networks', value: splitIds } },
			},
			{
				displayName: 'Who',
				name: 'who',
				type: 'options',
				options: [
					{ name: 'Agency', value: 'agency' },
					{ name: 'Business', value: 'business' },
					{ name: 'Creator', value: 'creator' },
					{ name: 'Developer', value: 'developer' },
				],
				default: 'creator',
				routing: { send: { type: 'body', property: 'answers.who' } },
			},
		],
	},
	{
		displayName: 'Mark Setup Complete',
		name: 'complete',
		type: 'boolean',
		default: false,
		displayOptions: show(['saveAnswers']),
		description: 'Whether to mark the setup questions as answered',
		routing: { send: { type: 'body', property: 'complete' } },
	},
];
