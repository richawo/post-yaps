import type { INodeProperties } from 'n8n-workflow';
import { addIdempotencyKey, operationField, parseJson, revisionField, showFor } from '../shared';

const show = showFor('postingQueue');

export const postingQueueDescription: INodeProperties[] = [
	operationField(
		'postingQueue',
		[
			{
				name: 'Get',
				value: 'get',
				action: 'Get the posting queue',
				description: 'The saved ordered backlog of undated drafts and the state of each',
				routing: { request: { method: 'GET', url: '/posting-queue' } },
			},
			{
				name: 'Replace',
				value: 'replace',
				action: 'Replace the posting queue',
				description: 'Replace the backlog with up to 20 undated drafts, in order. Does not schedule.',
				routing: {
					request: { method: 'PUT', url: '/posting-queue' },
					send: { preSend: [addIdempotencyKey] },
				},
			},
		],
		'get',
	),
	revisionField(
		show(['replace']),
		'The saved queue revision from Posting Queue → Get, or 0 when there is no queue yet',
		0,
	),
	{
		displayName: 'Rhythm ID',
		name: 'rhythmId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['replace']),
		description: 'The rhythm the queue follows',
		routing: { send: { type: 'body', property: 'rhythm.id' } },
	},
	{
		displayName: 'Rhythm Revision',
		name: 'rhythmRevision',
		type: 'number',
		required: true,
		default: 1,
		typeOptions: { minValue: 1 },
		displayOptions: show(['replace']),
		description: 'The saved revision of that rhythm, from Rhythm → Get Many',
		routing: { send: { type: 'body', property: 'rhythm.revision' } },
	},
	{
		displayName: 'Drafts',
		name: 'items',
		type: 'json',
		required: true,
		default: '[\n  {\n    "id": "",\n    "revision": 1\n  }\n]',
		displayOptions: show(['replace']),
		description: 'Up to 20 undated drafts in posting order, each with the post ID and revision',
		routing: { send: { type: 'body', property: 'items', value: parseJson } },
	},
];
