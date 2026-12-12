import type { INodeProperties } from 'n8n-workflow';
import { operationField, showFor } from '../shared';

const show = showFor('media');

export const mediaDescription: INodeProperties[] = [
	operationField(
		'media',
		[
			{
				name: 'Import From URL',
				value: 'importFromUrl',
				action: 'Import an image or video from a URL',
				description: 'Import a JPEG, PNG or WebP image (up to 20 MB) or an MP4 from a public HTTPS URL',
				routing: { request: { method: 'POST', url: '/media/from-url' } },
			},
		],
		'importFromUrl',
	),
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
];
