import type { INodeProperties } from 'n8n-workflow';
import { idUrl, limitField, operationField, showFor } from '../shared';

const show = showFor('delivery');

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

export const deliveryDescription: INodeProperties[] = [
	operationField(
		'delivery',
		[
			{
				name: 'Cancel',
				value: 'cancel',
				action: 'Cancel a scheduled delivery',
				routing: {
					request: { method: 'POST', url: idUrl('/deliveries', 'deliveryId', '/cancel') },
				},
			},
			{
				name: 'Get',
				value: 'get',
				action: 'Get a delivery',
				description: 'What happened when a post went to one account, with its link once published',
				routing: { request: { method: 'GET', url: idUrl('/deliveries', 'deliveryId') } },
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
		'getAll',
	),
	{
		displayName: 'Delivery ID',
		name: 'deliveryId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['get', 'cancel']),
	},
	{
		displayName: 'Status',
		name: 'status',
		type: 'options',
		options: DELIVERY_STATES.map((value) => ({ name: label(value), value })),
		default: 'all',
		displayOptions: show(['getAll']),
		routing: { send: { type: 'query', property: 'status' } },
	},
	limitField(show(['getAll']), 100, true),
];
