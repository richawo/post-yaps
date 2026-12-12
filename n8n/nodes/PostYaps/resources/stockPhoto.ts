import type { INodeProperties } from 'n8n-workflow';
import { operationField, showFor } from '../shared';

const show = showFor('stockPhoto');

export const stockPhotoDescription: INodeProperties[] = [
	operationField(
		'stockPhoto',
		[
			{
				name: 'Search',
				value: 'search',
				action: 'Search stock photos',
				description:
					'Search openly licensed photos from Openverse. Check the source and rights before use.',
				routing: { request: { method: 'GET', url: '/stock' } },
			},
		],
		'search',
	),
	{
		displayName: 'Query',
		name: 'q',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['search']),
		routing: { send: { type: 'query', property: 'q' } },
	},
	{
		displayName: 'Page',
		name: 'page',
		type: 'number',
		default: 1,
		typeOptions: { minValue: 1, maxValue: 12 },
		displayOptions: show(['search']),
		description: 'Page of 20 results, from 1 to 12',
		routing: { send: { type: 'query', property: 'page' } },
	},
];
