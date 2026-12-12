import type { INodeProperties } from 'n8n-workflow';
import {
	accountOptions,
	idUrl,
	operationField,
	revisionField,
	showFor,
	withBodyDefaults,
} from '../shared';

const show = showFor('rhythm');
const rhythmUrl = (suffix = '') => idUrl('/rhythms', 'rhythmId', suffix);

const DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];

export const rhythmDescription: INodeProperties[] = [
	operationField(
		'rhythm',
		[
			{
				name: 'Archive',
				value: 'archive',
				action: 'Archive a rhythm',
				routing: {
					request: { method: 'POST', url: rhythmUrl('/archive') },
					send: { preSend: [withBodyDefaults({ archived: true })] },
				},
			},
			{
				name: 'Create or Update',
				value: 'upsert',
				action: 'Create or update a rhythm',
				description:
					'Create a new record, or update the current one if it already exists (upsert)',
				routing: { request: { method: 'PUT', url: rhythmUrl() } },
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many rhythms',
				description: 'Saved weekly posting rhythms with their revision and archive state',
				routing: { request: { method: 'GET', url: '/rhythms' } },
			},
			{
				name: 'Preview Times',
				value: 'preview',
				action: 'Preview the next times of a rhythm',
				description:
					'The next free times from a rhythm, for Post → Plan Times. Changes nothing.',
				routing: { request: { method: 'GET', url: rhythmUrl('/preview') } },
			},
			{
				name: 'Restore',
				value: 'restore',
				action: 'Restore an archived rhythm',
				routing: {
					request: { method: 'POST', url: rhythmUrl('/archive') },
					send: { preSend: [withBodyDefaults({ archived: false })] },
				},
			},
		],
		'getAll',
	),
	{
		displayName: 'Rhythm ID',
		name: 'rhythmId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['archive', 'preview', 'restore', 'upsert']),
		description:
			'A UUID. To create a rhythm, choose a new UUID and keep it if you retry, with revision 0. A rhythm plans times; it never schedules or publishes by itself.',
	},
	revisionField(
		show(['archive', 'restore']),
		'The saved revision of the rhythm, from Rhythm → Get Many',
	),
	revisionField(
		show(['upsert']),
		'0 to create a rhythm, or its saved revision to edit it',
		0,
	),

	// Create or Update
	{
		displayName: 'Name',
		name: 'name',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['upsert']),
		routing: { send: { type: 'body', property: 'name' } },
	},
	{
		displayName: 'Timezone',
		name: 'timezone',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'Europe/London',
		displayOptions: show(['upsert']),
		routing: { send: { type: 'body', property: 'timezone' } },
	},
	{
		displayName: 'Slots',
		name: 'slots',
		type: 'fixedCollection',
		typeOptions: { multipleValues: true },
		required: true,
		default: {},
		placeholder: 'Add Slot',
		displayOptions: show(['upsert']),
		description: 'From 1 to 35 weekly posting times',
		options: [
			{
				displayName: 'Slot',
				name: 'slot',
				values: [
					{
						displayName: 'Day',
						name: 'day',
						type: 'options',
						options: DAYS.map((name, index) => ({ name, value: index + 1 })),
						default: 1,
					},
					{
						displayName: 'Time',
						name: 'time',
						type: 'string',
						default: '09:00',
						placeholder: '09:00',
						description: 'HH:mm in the rhythm timezone',
					},
				],
			},
		],
		routing: {
			send: {
				type: 'body',
				property: 'slots',
				value: '={{ ($value.slot || []).map(slot => ({ day: slot.day, time: slot.time })) }}',
			},
		},
	},
	{
		displayName: 'Additional Fields',
		name: 'additionalFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: show(['upsert']),
		options: [
			{
				displayName: 'Account Names or IDs',
				name: 'channelIds',
				type: 'multiOptions',
				default: [],
				description:
					'Accounts these slots apply to; leave out for every account. Choose from the list, or specify IDs using an <a href="https://docs.n8n.io/code/expressions/">expression</a>.',
				typeOptions: accountOptions,
				routing: { send: { type: 'body', property: 'channelIds' } },
			},
		],
	},

	// Preview Times
	{
		displayName: 'Revision',
		name: 'previewRevision',
		type: 'number',
		required: true,
		default: 1,
		typeOptions: { minValue: 1 },
		displayOptions: show(['preview']),
		description: 'The saved revision of the rhythm, from Rhythm → Get Many',
		routing: { send: { type: 'query', property: 'revision' } },
	},
	{
		displayName: 'From',
		name: 'from',
		type: 'string',
		required: true,
		default: '',
		placeholder: '2026-12-20T00:00:00Z',
		displayOptions: show(['preview']),
		description: 'ISO time with Z or a UTC offset, between one minute and 366 days from now',
		routing: { send: { type: 'query', property: 'from' } },
	},
	{
		displayName: 'Count',
		name: 'count',
		type: 'number',
		required: true,
		default: 5,
		typeOptions: { minValue: 1, maxValue: 20 },
		displayOptions: show(['preview']),
		description: 'How many times to return, up to 20',
		routing: { send: { type: 'query', property: 'count' } },
	},
];
