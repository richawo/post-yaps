import type { INodeProperties } from 'n8n-workflow';
import { idUrl, omitEmpty, operationField, showFor } from '../shared';

const show = showFor('webhook');
const webhookUrl = (suffix = '') => idUrl('/webhooks', 'webhookId', suffix);

const EVENTS = [
	{ name: 'Account Connected', value: 'account.connected' },
	{ name: 'Account Disconnected', value: 'account.disconnected' },
	{ name: 'Delivery Failed', value: 'delivery.failed' },
	{ name: 'Delivery in TikTok Inbox', value: 'delivery.inbox' },
	{ name: 'Delivery Needs Review', value: 'delivery.needs_review' },
	{ name: 'Delivery Published', value: 'delivery.published' },
];

export const webhookDescription: INodeProperties[] = [
	operationField(
		'webhook',
		[
			{
				name: 'Create',
				value: 'create',
				action: 'Create a webhook',
				description:
					'Register a URL for delivery outcomes and account changes. The signing secret is returned only once.',
				routing: { request: { method: 'POST', url: '/webhooks' } },
			},
			{
				name: 'Delete',
				value: 'delete',
				action: 'Delete a webhook',
				routing: { request: { method: 'DELETE', url: webhookUrl() } },
			},
			{
				name: 'Get Deliveries',
				value: 'getDeliveries',
				action: 'Get recent events sent to a webhook',
				description: 'The 25 most recent events sent to one webhook, with attempts and outcomes',
				routing: { request: { method: 'GET', url: webhookUrl('/deliveries') } },
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many webhooks',
				routing: {
					request: { method: 'GET', url: '/webhooks' },
					output: { postReceive: [{ type: 'rootProperty', properties: { property: 'webhooks' } }] },
				},
			},
			{
				name: 'Send Test',
				value: 'test',
				action: 'Send a test event to a webhook',
				description: 'Send a signed webhook.test event now and return the result',
				routing: { request: { method: 'POST', url: webhookUrl('/test') } },
			},
		],
		'getAll',
	),
	{
		displayName: 'Webhook ID',
		name: 'webhookId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['delete', 'getDeliveries', 'test']),
	},

	// Create
	{
		displayName: 'URL',
		name: 'url',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'https://example.com/post-yaps',
		displayOptions: show(['create']),
		routing: { send: { type: 'body', property: 'url' } },
	},
	{
		displayName: 'Events',
		name: 'events',
		type: 'multiOptions',
		options: EVENTS,
		default: [],
		displayOptions: show(['create']),
		description: 'Events to send. Leave empty for all of them.',
		routing: {
			send: {
				type: 'body',
				property: 'events',
				value: '={{ $value.length ? $value : undefined }}',
			},
		},
	},
	{
		displayName: 'Description',
		name: 'description',
		type: 'string',
		default: '',
		displayOptions: show(['create']),
		routing: { send: { type: 'body', property: 'description', value: omitEmpty } },
	},
];
