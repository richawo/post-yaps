import type { INodeProperties } from 'n8n-workflow';
import { idUrl, limitField, omitEmpty, operationField, showFor, withBodyDefaults } from '../shared';

const show = showFor('media');
const emptyBody = { preSend: [withBodyDefaults({})] };

export const mediaDescription: INodeProperties[] = [
	operationField(
		'media',
		[
			{
				name: 'Generate Image',
				value: 'generate',
				action: 'Generate an AI image into the media library',
				description: 'Generate a portrait, story or square image. Limited per workspace per day.',
				routing: { request: { method: 'POST', url: '/media/generate' } },
			},
			{
				name: 'Get AI Usage',
				value: 'getAiUsage',
				action: 'Get the daily AI image allowance',
				routing: { request: { method: 'GET', url: '/media/ai-usage' } },
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many media files',
				description: 'Read the media library or the trash, with filters',
				routing: { request: { method: 'GET', url: '/media' } },
			},
			{
				name: 'Import From URL',
				value: 'importFromUrl',
				action: 'Import an image or video from a URL',
				description:
					'Import a JPEG, PNG or WebP image (up to 20 MB) or an MP4 (up to 512 MB) from a public HTTPS URL',
				routing: { request: { method: 'POST', url: '/media/from-url' } },
			},
			{
				name: 'Move to Trash',
				value: 'trash',
				action: 'Move a media file to the trash',
				description: 'Move an unused file to the trash, where it can be restored for seven days',
				routing: {
					request: { method: 'POST', url: idUrl('/media', 'mediaId', '/trash') },
					send: emptyBody,
				},
			},
			{
				name: 'Restore',
				value: 'restore',
				action: 'Restore a media file from the trash',
				routing: {
					request: { method: 'POST', url: idUrl('/media', 'mediaId', '/restore') },
					send: emptyBody,
				},
			},
		],
		'importFromUrl',
	),

	// Import From URL
	{
		displayName: 'URL',
		name: 'url',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'https://example.com/slide-1.png',
		displayOptions: show(['importFromUrl']),
		routing: { send: { type: 'body', property: 'url' } },
	},
	{
		displayName: 'Name',
		name: 'name',
		type: 'string',
		default: '',
		displayOptions: show(['importFromUrl']),
		routing: { send: { type: 'body', property: 'name', value: '={{ $value || undefined }}' } },
	},

	// Move to Trash, Restore
	{
		displayName: 'Media ID',
		name: 'mediaId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['restore', 'trash']),
	},

	// Generate Image
	{
		displayName: 'Prompt',
		name: 'prompt',
		type: 'string',
		typeOptions: { rows: 4 },
		required: true,
		default: '',
		displayOptions: show(['generate']),
		routing: { send: { type: 'body', property: 'prompt' } },
	},
	{
		displayName: 'Aspect',
		name: 'aspect',
		type: 'options',
		options: [
			{ name: 'Portrait', value: 'portrait' },
			{ name: 'Square', value: 'square' },
			{ name: 'Story', value: 'story' },
		],
		default: 'portrait',
		displayOptions: show(['generate']),
		routing: { send: { type: 'body', property: 'aspect' } },
	},

	// Get Many
	limitField(show(['getAll']), 50),
	{
		displayName: 'Filters',
		name: 'filters',
		type: 'collection',
		placeholder: 'Add Filter',
		default: {},
		displayOptions: show(['getAll']),
		options: [
			{
				displayName: 'Cursor',
				name: 'cursor',
				type: 'string',
				default: '',
				description: 'The nextCursor of the previous page',
				routing: { send: { type: 'query', property: 'cursor', value: omitEmpty } },
			},
			{
				displayName: 'IDs',
				name: 'ids',
				type: 'string',
				default: '',
				description: 'Up to 35 comma-separated media IDs to read back exactly',
				routing: { send: { type: 'query', property: 'ids', value: omitEmpty } },
			},
			{
				displayName: 'In Trash',
				name: 'trash',
				type: 'boolean',
				default: false,
				description: 'Whether to list the trash instead of the library',
				routing: { send: { type: 'query', property: 'trash', value: '={{ String($value) }}' } },
			},
			{
				displayName: 'Kind',
				name: 'kind',
				type: 'options',
				options: [
					{ name: 'Image', value: 'image' },
					{ name: 'Video', value: 'video' },
				],
				default: 'image',
				routing: { send: { type: 'query', property: 'kind' } },
			},
			{
				displayName: 'Search',
				name: 'q',
				type: 'string',
				default: '',
				routing: { send: { type: 'query', property: 'q', value: omitEmpty } },
			},
		],
	},
];
