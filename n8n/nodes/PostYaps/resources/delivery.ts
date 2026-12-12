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
			{
				name: 'Reschedule',
				value: 'reschedule',
				action: 'Move a scheduled delivery to a new time',
				description: 'Move one scheduled delivery before it is submitted. Its content stays as scheduled.',
				routing: {
					request: { method: 'POST', url: idUrl('/deliveries', 'deliveryId', '/reschedule') },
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
		displayOptions: show(['cancel', 'get', 'reschedule']),
	},
	{
		displayName: 'New Time',
		name: 'scheduledAt',
		type: 'string',
		required: true,
		default: '',
		placeholder: '2026-12-20T09:00:00Z',
		displayOptions: show(['reschedule']),
		description: 'ISO 8601 time with Z or a UTC offset, between one minute and 366 days from now',
		routing: { send: { type: 'body', property: 'scheduledAt' } },
	},
	{
		displayName: 'Current Time (Epoch Ms)',
		name: 'expectedScheduledAt',
		type: 'number',
		required: true,
		default: 0,
		displayOptions: show(['reschedule']),
		description:
			'The scheduledAt field of Delivery → Get, in epoch milliseconds. Stops you moving a delivery that changed since you read it.',
		routing: { send: { type: 'body', property: 'expectedScheduledAt' } },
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
