import type { INodeProperties } from 'n8n-workflow';
import { operationField, parseJson, splitIds } from '../shared';

export const allowanceDescription: INodeProperties[] = [
	operationField(
		'allowance',
		[
			{
				name: 'Forecast',
				value: 'forecast',
				action: 'Forecast what new posts would add to this month',
				description:
					"What scheduling some drafts, or a new post, would add to this month's posts. Changes nothing.",
				routing: { request: { method: 'POST', url: '/allowance/forecast' } },
			},
			{
				name: 'Get',
				value: 'get',
				action: "Get this month's post allowance",
				description:
					"This month's posts: plan, used, in flight and already scheduled before the reset",
				routing: { request: { method: 'GET', url: '/allowance/forecast' } },
			},
		],
		'get',
	),
	{
		displayName: 'Forecast For',
		name: 'forecastFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: { show: { resource: ['allowance'], operation: ['forecast'] } },
		description:
			'Saved drafts to schedule, or the accounts and caption of a new post. Scheduled posts are already counted.',
		options: [
			{
				displayName: 'Account IDs',
				name: 'channelIds',
				type: 'string',
				default: '',
				description: 'Comma-separated accounts for a new post with the caption below',
				routing: { send: { type: 'body', property: 'channelIds', value: splitIds } },
			},
			{
				displayName: 'Caption',
				name: 'caption',
				type: 'string',
				typeOptions: { rows: 4 },
				default: '',
				description: 'Caption of the new post. X counts by caption.',
				routing: { send: { type: 'body', property: 'caption' } },
			},
			{
				displayName: 'Post IDs',
				name: 'postIds',
				type: 'string',
				default: '',
				description: 'Comma-separated saved drafts to schedule, up to 50',
				routing: { send: { type: 'body', property: 'postIds', value: splitIds } },
			},
			{
				displayName: 'Targets',
				name: 'targets',
				type: 'json',
				default: '[\n  {\n    "channelId": "",\n    "caption": ""\n  }\n]',
				description: 'Accounts for a new post, each with channelId and an optional caption',
				routing: { send: { type: 'body', property: 'targets', value: parseJson } },
			},
		],
	},
];
