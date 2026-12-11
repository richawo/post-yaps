import type { INodeProperties } from 'n8n-workflow';

const DELIVERY_STATES = [
	'all',
	'attention',
	'cancelled',
	'failed',
	'inbox',
	'needs_review',
	'polling',
	'preparing',
	'published',
	'scheduled',
	'submitting',
];
const label = (value: string) =>
	value.replace('_', ' ').replace(/^./, (first) => first.toUpperCase());

export const accountDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: { resource: ['account'] } },
		options: [
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many accounts',
				routing: {
					request: { method: 'GET', url: '/channels' },
					output: { postReceive: [{ type: 'rootProperty', properties: { property: 'channels' } }] },
				},
			},
		],
		default: 'getAll',
	},
];

export const deliveryDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: { resource: ['delivery'] } },
		options: [
			{
				name: 'Cancel',
				value: 'cancel',
				action: 'Cancel a scheduled delivery',
				routing: {
					request: {
						method: 'POST',
						url: '=/deliveries/{{ encodeURIComponent($parameter.deliveryId) }}/cancel',
					},
				},
			},
			{
				name: 'Get',
				value: 'get',
				action: 'Get a delivery',
				description: 'What happened when a post went to one account, with its link once published',
				routing: {
					request: { method: 'GET', url: '=/deliveries/{{ encodeURIComponent($parameter.deliveryId) }}' },
				},
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many deliveries',
				routing: {
					request: { method: 'GET', url: '/posts', qs: { kind: 'deliveries' } },
					output: { postReceive: [{ type: 'rootProperty', properties: { property: 'deliveries' } }] },
				},
			},
		],
		default: 'getAll',
	},
	{
		displayName: 'Delivery ID',
		name: 'deliveryId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: { show: { resource: ['delivery'], operation: ['get', 'cancel'] } },
	},
	{
		displayName: 'Status',
		name: 'status',
		type: 'options',
		options: DELIVERY_STATES.map((value) => ({ name: label(value), value })),
		default: 'all',
		displayOptions: { show: { resource: ['delivery'], operation: ['getAll'] } },
		routing: { send: { type: 'query', property: 'status' } },
	},
	{
		displayName: 'Limit',
		name: 'limit',
		type: 'number',
		default: 50,
		typeOptions: { minValue: 1, maxValue: 100 },
		displayOptions: { show: { resource: ['delivery'], operation: ['getAll'] } },
		description: 'Max number of results to return',
		routing: { send: { type: 'query', property: 'limit' }, output: { maxResults: '={{ $value }}' } },
	},
];

export const mediaDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: { resource: ['media'] } },
		options: [
			{
				name: 'Import From URL',
				value: 'importFromUrl',
				action: 'Import an image or video from a URL',
				description: 'Import a JPEG, PNG or WebP image (up to 20 MB) or an MP4 from a public HTTPS URL',
				routing: { request: { method: 'POST', url: '/media/from-url' } },
			},
		],
		default: 'importFromUrl',
	},
	{
		displayName: 'URL',
		name: 'url',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'https://example.com/slide-1.png',
		displayOptions: { show: { resource: ['media'], operation: ['importFromUrl'] } },
		routing: { send: { type: 'body', property: 'url' } },
	},
	{
		displayName: 'Name',
		name: 'name',
		type: 'string',
		default: '',
		displayOptions: { show: { resource: ['media'], operation: ['importFromUrl'] } },
		routing: { send: { type: 'body', property: 'name', value: '={{ $value || undefined }}' } },
	},
];

export const workspaceDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: { resource: ['workspace'] } },
		options: [
			{
				name: 'Get',
				value: 'get',
				action: 'Get the workspace',
				description: 'Accounts with their platform rules, what this key may do, and limits',
				routing: { request: { method: 'GET', url: '/workspace' } },
			},
		],
		default: 'get',
	},
];
