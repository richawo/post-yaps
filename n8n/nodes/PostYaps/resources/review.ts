import type { INodeProperties } from 'n8n-workflow';
import { limitField, omitEmpty, operationField, showFor } from '../shared';

const show = showFor('review');

export const reviewDescription: INodeProperties[] = [
	operationField(
		'review',
		[
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many reviews',
				description:
					'Review requests and owner decisions. To request one, use Post → Request Review.',
				routing: { request: { method: 'GET', url: '/reviews' } },
			},
		],
		'getAll',
	),
	{
		displayName: 'State',
		name: 'filter',
		type: 'options',
		options: [
			{ name: 'All', value: 'all' },
			{ name: 'Approved', value: 'approved' },
			{ name: 'Changes Requested', value: 'changes_requested' },
			{ name: 'Pending', value: 'pending' },
		],
		default: 'all',
		displayOptions: show(['getAll']),
		routing: { send: { type: 'query', property: 'filter' } },
	},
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
				displayName: 'Post ID',
				name: 'postId',
				type: 'string',
				default: '',
				routing: { send: { type: 'query', property: 'postId', value: omitEmpty } },
			},
		],
	},
];
