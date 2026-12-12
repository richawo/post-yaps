import type { INodeProperties } from 'n8n-workflow';
import { operationField, showFor } from '../shared';

const show = showFor('caption');

export const captionDescription: INodeProperties[] = [
	operationField(
		'caption',
		[
			{
				name: 'Get Usage',
				value: 'getUsage',
				action: 'Get the daily caption suggestion allowance',
				routing: { request: { method: 'GET', url: '/captions/usage' } },
			},
			{
				name: 'Suggest',
				value: 'suggest',
				action: 'Suggest a caption',
				description:
					'Draft, rewrite or shorten a caption. Uses one daily suggestion; never saves or publishes.',
				routing: { request: { method: 'POST', url: '/captions/assist' } },
			},
		],
		'suggest',
	),
	{
		displayName: 'Mode',
		name: 'mode',
		type: 'options',
		options: [
			{ name: 'Draft', value: 'draft' },
			{ name: 'Rewrite', value: 'rewrite' },
			{ name: 'Shorten', value: 'shorten' },
		],
		default: 'draft',
		displayOptions: show(['suggest']),
		routing: { send: { type: 'body', property: 'mode' } },
	},
	{
		displayName: 'Caption',
		name: 'caption',
		type: 'string',
		typeOptions: { rows: 4 },
		default: '',
		displayOptions: show(['suggest']),
		description: 'The caption to rewrite or shorten. Can be empty when drafting.',
		routing: { send: { type: 'body', property: 'caption' } },
	},
	{
		displayName: 'Instruction',
		name: 'instruction',
		type: 'string',
		typeOptions: { rows: 2 },
		required: true,
		default: '',
		displayOptions: show(['suggest']),
		description: 'What the caption should say or how to change it',
		routing: { send: { type: 'body', property: 'instruction' } },
	},
];
