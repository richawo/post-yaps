import type { INodeProperties } from 'n8n-workflow';
import { limitField, omitEmpty, operationField, showFor } from '../shared';

const show = showFor('insight');

export const insightDescription: INodeProperties[] = [
	operationField(
		'insight',
		[
			{
				name: 'Get History',
				value: 'getHistory',
				action: 'Get the metric history of a delivery',
				description: 'Timestamped cumulative metrics for one published delivery, newest first',
				routing: { request: { method: 'GET', url: '/insights/history' } },
			},
			{
				name: 'Get Report',
				value: 'getReport',
				action: 'Get delivery analytics',
				description: 'Totals, a chart series and top posts for 7 days to five years',
				routing: { request: { method: 'GET', url: '/insights', qs: { format: 'json' } } },
			},
		],
		'getReport',
	),

	// Get Report
	{
		displayName: 'Period',
		name: 'days',
		type: 'options',
		options: [
			{ name: 'Last 7 Days', value: 7 },
			{ name: 'Last 30 Days', value: 30 },
			{ name: 'Last 90 Days', value: 90 },
			{ name: 'Last Year', value: 365 },
			{ name: 'Last 5 Years', value: 1825 },
		],
		default: 30,
		displayOptions: show(['getReport']),
		routing: { send: { type: 'query', property: 'days' } },
	},
	{
		displayName: 'Options',
		name: 'options',
		type: 'collection',
		placeholder: 'Add Option',
		default: {},
		displayOptions: show(['getReport']),
		options: [
			{
				displayName: 'Account IDs',
				name: 'channels',
				type: 'string',
				default: '',
				description: 'Comma-separated accounts to cover, up to 100. Leave out for the whole workspace.',
				routing: { send: { type: 'query', property: 'channels', value: omitEmpty } },
			},
			{
				displayName: 'Timezone',
				name: 'timezone',
				type: 'string',
				default: '',
				placeholder: 'Europe/London',
				routing: { send: { type: 'query', property: 'timezone', value: omitEmpty } },
			},
		],
	},

	// Get History
	{
		displayName: 'Delivery ID',
		name: 'deliveryId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['getHistory']),
		routing: { send: { type: 'query', property: 'deliveryId' } },
	},
	limitField(show(['getHistory']), 200),
	{
		displayName: 'Before',
		name: 'before',
		type: 'number',
		default: 0,
		displayOptions: show(['getHistory']),
		description: 'The nextBefore of the previous page. Leave 0 for the first page.',
		routing: {
			send: { type: 'query', property: 'before', value: '={{ $value || undefined }}' },
		},
	},
];
