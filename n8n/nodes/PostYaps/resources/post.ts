import type { INodeProperties } from 'n8n-workflow';
import { accountOptions, addIdempotencyKey, limitField, splitIds } from '../shared';

const forPost = { resource: ['post'] };
const show = (operation: string[]) => ({ show: { ...forPost, operation } });

const revisionField = (operation: string[]): INodeProperties => ({
	displayName: 'Revision',
	name: 'revision',
	type: 'number',
	required: true,
	default: 1,
	typeOptions: { minValue: 1 },
	displayOptions: show(operation),
	description:
		'The revision you are acting on: the post.revision field of the Create Draft output. Stops you scheduling a version nobody approved.',
	routing: { send: { type: 'body', property: 'revision' } },
});

export const postDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: forPost },
		options: [
			{
				name: 'Add to Queue',
				value: 'queue',
				action: 'Add a draft to the posting queue',
				description:
					'Schedule a draft at the next free slot of a rhythm. Publishes to real accounts.',
				routing: {
					request: { method: 'POST', url: '=/posts/{{ encodeURIComponent($parameter.postId) }}/queue' },
					send: { preSend: [addIdempotencyKey] },
				},
			},
			{
				name: 'Create Draft',
				value: 'create',
				action: 'Create a draft post',
				description: 'Create a draft for one or more accounts. Never publishes.',
				routing: {
					request: { method: 'POST', url: '/posts/quick' },
					send: { preSend: [addIdempotencyKey] },
				},
			},
			{
				name: 'Get',
				value: 'get',
				action: 'Get a post',
				routing: {
					request: { method: 'GET', url: '=/posts/{{ encodeURIComponent($parameter.postId) }}' },
				},
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many posts',
				routing: {
					request: { method: 'GET', url: '/posts', qs: { kind: 'posts' } },
					output: { postReceive: [{ type: 'rootProperty', properties: { property: 'posts' } }] },
				},
			},
			{
				name: 'Request Review',
				value: 'review',
				action: 'Ask the workspace owner to approve a draft',
				routing: {
					request: { method: 'POST', url: '=/posts/{{ encodeURIComponent($parameter.postId) }}/review' },
				},
			},
			{
				name: 'Schedule',
				value: 'schedule',
				action: 'Schedule a draft at its saved time',
				description: 'Publishes to real accounts at the time saved on the draft',
				routing: {
					request: { method: 'POST', url: '=/posts/{{ encodeURIComponent($parameter.postId) }}/schedule' },
					send: { preSend: [addIdempotencyKey] },
				},
			},
		],
		default: 'create',
	},

	// Create Draft
	{
		displayName: 'Caption',
		name: 'caption',
		type: 'string',
		typeOptions: { rows: 6 },
		required: true,
		default: '',
		displayOptions: show(['create']),
		routing: { send: { type: 'body', property: 'caption' } },
	},
	{
		displayName: 'Account Names or IDs',
		name: 'channelIds',
		type: 'multiOptions',
		required: true,
		default: [],
		displayOptions: show(['create']),
		description:
			'Where to post. Choose from the list, or specify IDs using an <a href="https://docs.n8n.io/code/expressions/">expression</a>.',
		typeOptions: accountOptions,
		routing: { send: { type: 'body', property: 'channelIds' } },
	},
	{
		displayName: 'Additional Fields',
		name: 'additionalFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: show(['create']),
		options: [
			{
				displayName: 'Media IDs',
				name: 'mediaIds',
				type: 'string',
				default: '',
				description: 'Comma-separated media IDs, for example from Media → Import From URL',
				routing: { send: { type: 'body', property: 'mediaIds', value: splitIds } },
			},
			{
				displayName: 'Planned Time',
				name: 'scheduledAt',
				type: 'string',
				default: '',
				placeholder: '2026-12-20T09:00:00Z',
				description:
					'ISO 8601 time to save on the draft. Saving a time does not publish; use Schedule for that.',
				routing: { send: { type: 'body', property: 'scheduledAt' } },
			},
			{
				displayName: 'Timezone',
				name: 'timezone',
				type: 'string',
				default: '',
				placeholder: 'Europe/London',
				routing: { send: { type: 'body', property: 'timezone' } },
			},
			{
				displayName: 'Title',
				name: 'title',
				type: 'string',
				default: '',
				description: 'Used by networks that have titles, such as YouTube and Pinterest',
				routing: { send: { type: 'body', property: 'title' } },
			},
		],
	},

	// Post ID for single-post operations
	{
		displayName: 'Post ID',
		name: 'postId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['get', 'schedule', 'queue', 'review']),
	},
	revisionField(['schedule', 'queue', 'review']),
	{
		displayName: 'Additional Fields',
		name: 'queueFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: show(['queue']),
		options: [
			{
				displayName: 'Rhythm ID',
				name: 'rhythmId',
				type: 'string',
				default: '',
				description:
					'A saved rhythm covering every account on the post. Leave out for the default rhythm. Needs Rhythm Revision.',
				routing: { send: { type: 'body', property: 'rhythm.id' } },
			},
			{
				displayName: 'Rhythm Revision',
				name: 'rhythmRevision',
				type: 'number',
				default: 1,
				typeOptions: { minValue: 1 },
				description: 'The saved revision of that rhythm, from Rhythm → Get Many',
				routing: { send: { type: 'body', property: 'rhythm.revision' } },
			},
			{
				displayName: 'Stagger Minutes',
				name: 'staggerMinutes',
				type: 'number',
				default: 0,
				typeOptions: { minValue: 0, maxValue: 120 },
				description:
					"Minutes between each account's delivery. Leave out to keep the draft's saved stagger.",
				routing: { send: { type: 'body', property: 'staggerMinutes' } },
			},
		],
	},

	// Get Many
	limitField(show(['getAll']), 100, true),
	{
		displayName: 'Filters',
		name: 'filters',
		type: 'collection',
		placeholder: 'Add Filter',
		default: {},
		displayOptions: show(['getAll']),
		options: [
			{
				displayName: 'Post State',
				name: 'postState',
				type: 'options',
				options: [
					{ name: 'All', value: 'all' },
					{ name: 'Draft', value: 'draft' },
					{ name: 'Archived', value: 'archived' },
				],
				default: 'all',
				routing: { send: { type: 'query', property: 'postState' } },
			},
			{
				displayName: 'Search',
				name: 'q',
				type: 'string',
				default: '',
				routing: { send: { type: 'query', property: 'q' } },
			},
		],
	},
];
