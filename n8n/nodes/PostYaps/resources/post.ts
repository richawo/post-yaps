import type { INodeProperties } from 'n8n-workflow';
import {
	accountOptions,
	addIdempotencyKey,
	idUrl,
	limitField,
	parseJson,
	revisionField,
	showFor,
	splitIds,
} from '../shared';

const show = showFor('post');
const postUrl = (suffix = '') => idUrl('/posts', 'postId', suffix);
const keyed = { preSend: [addIdempotencyKey] };

const DOCUMENT_OPERATIONS = ['createFromDocument', 'update'];
const TARGETS_EXAMPLE = JSON.stringify(
	[{ channelId: '', provider: '', caption: '', settings: {} }],
	null,
	2,
);
const POST_REVISIONS_EXAMPLE = JSON.stringify([{ id: '', revision: 1 }], null, 2);

/** Rhythm and backlog references used when planning or importing drafts. */
const automationReferences: INodeProperties[] = [
	{
		displayName: 'Queue Revision',
		name: 'queueRevision',
		type: 'number',
		default: 0,
		typeOptions: { minValue: 0 },
		description: 'The saved posting queue revision, from Posting Queue → Get',
		routing: { send: { type: 'body', property: 'queue.revision' } },
	},
	{
		displayName: 'Rhythm ID',
		name: 'rhythmId',
		type: 'string',
		default: '',
		description: 'A saved rhythm. Needs Rhythm Revision.',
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
];

export const postDescription: INodeProperties[] = [
	{
		displayName: 'Operation',
		name: 'operation',
		type: 'options',
		noDataExpression: true,
		displayOptions: { show: { resource: ['post'] } },
		options: [
			{
				name: 'Add to Queue',
				value: 'queue',
				action: 'Add a draft to the posting queue',
				description:
					'Schedule a draft at the next free slot of a rhythm. Publishes to real accounts.',
				routing: { request: { method: 'POST', url: postUrl('/queue') }, send: keyed },
			},
			{
				name: 'Archive',
				value: 'archive',
				action: 'Archive a draft',
				routing: { request: { method: 'POST', url: postUrl('/archive') } },
			},
			{
				name: 'Check Before Scheduling',
				value: 'preflight',
				action: 'Check a draft for issues that would block scheduling',
				routing: { request: { method: 'GET', url: postUrl('/preflight') } },
			},
			{
				name: 'Create Draft',
				value: 'create',
				action: 'Create a draft post',
				description: 'Create a draft for one or more accounts. Never publishes.',
				routing: { request: { method: 'POST', url: '/posts/quick' }, send: keyed },
			},
			{
				name: 'Create Draft From Document',
				value: 'createFromDocument',
				action: 'Create a draft from a full content document',
				description:
					'Create a draft with per-account targets and settings. Never publishes.',
				routing: { request: { method: 'POST', url: '/posts' }, send: keyed },
			},
			{
				name: 'Create Many Drafts',
				value: 'createMany',
				action: 'Create up to 20 drafts at once',
				description: 'Create up to 20 drafts in one request; all or none are saved',
				routing: { request: { method: 'POST', url: '/posts/quick-batch' }, send: keyed },
			},
			{
				name: 'Get',
				value: 'get',
				action: 'Get a post',
				routing: { request: { method: 'GET', url: postUrl() } },
			},
			{
				name: 'Get Analytics',
				value: 'getAnalytics',
				action: 'Get the latest metrics for a post',
				description: 'Latest views, likes, comments and shares for each delivery of the post',
				routing: { request: { method: 'GET', url: postUrl('/analytics') } },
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
				name: 'Import Drafts',
				value: 'import',
				action: 'Import up to 50 full drafts at once',
				description: 'Create up to 50 drafts from full content documents; all or none are saved',
				routing: { request: { method: 'POST', url: '/posts/import' }, send: keyed },
			},
			{
				name: 'Import From Feed',
				value: 'importFromFeed',
				action: 'Import feed articles as drafts',
				description:
					'Create drafts from RSS or Atom articles, optionally adding them to the posting queue',
				routing: { request: { method: 'POST', url: '/posts/feed-import' }, send: keyed },
			},
			{
				name: 'Plan Times',
				value: 'plan',
				action: 'Save or clear planned times on drafts',
				description: 'Saves planned times on up to 20 drafts. Does not schedule.',
				routing: { request: { method: 'POST', url: '/posts/plan' }, send: keyed },
			},
			{
				name: 'Request Review',
				value: 'review',
				action: 'Ask the workspace owner to approve a draft',
				routing: { request: { method: 'POST', url: postUrl('/review') } },
			},
			{
				name: 'Restore',
				value: 'restore',
				action: 'Restore an archived post as a draft',
				routing: { request: { method: 'POST', url: postUrl('/restore') } },
			},
			{
				name: 'Schedule',
				value: 'schedule',
				action: 'Schedule a draft at its saved time',
				description: 'Publishes to real accounts at the time saved on the draft',
				routing: { request: { method: 'POST', url: postUrl('/schedule') }, send: keyed },
			},
			{
				name: 'Schedule Many',
				value: 'scheduleMany',
				action: 'Schedule up to 20 drafts at their saved times',
				description: 'Publishes to real accounts; all or none are scheduled',
				routing: { request: { method: 'POST', url: '/posts/schedule-batch' }, send: keyed },
			},
			{
				name: 'Update',
				value: 'update',
				action: 'Replace a draft',
				description: 'Replace the whole draft at its current revision',
				routing: { request: { method: 'PUT', url: postUrl() } },
			},
		],
		default: 'create',
	},

	// Post ID and revision for single-post operations
	{
		displayName: 'Post ID',
		name: 'postId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show([
			'archive',
			'get',
			'getAnalytics',
			'preflight',
			'queue',
			'restore',
			'review',
			'schedule',
			'update',
		]),
	},
	revisionField(
		show(['archive', 'queue', 'restore', 'review', 'schedule', 'update']),
		'The revision you are acting on: the revision field of the Get or Create Draft output. Stops you acting on a version nobody saw.',
	),

	// Create Draft, Create Draft From Document, Update
	{
		displayName: 'Title',
		name: 'title',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(DOCUMENT_OPERATIONS),
		routing: { send: { type: 'body', property: 'title' } },
	},
	{
		displayName: 'Caption',
		name: 'caption',
		type: 'string',
		typeOptions: { rows: 6 },
		required: true,
		default: '',
		displayOptions: show(['create', ...DOCUMENT_OPERATIONS]),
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
		displayName: 'Timezone',
		name: 'timezone',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'Europe/London',
		displayOptions: show([...DOCUMENT_OPERATIONS, 'importFromFeed']),
		routing: { send: { type: 'body', property: 'timezone' } },
	},
	{
		displayName: 'Targets',
		name: 'targets',
		type: 'json',
		required: true,
		default: TARGETS_EXAMPLE,
		displayOptions: show(DOCUMENT_OPERATIONS),
		description:
			'Up to 30 accounts, each with channelId, provider and settings, and an optional per-account caption. The workspace output lists each account\'s settings.',
		routing: { send: { type: 'body', property: 'targets', value: parseJson } },
	},
	{
		displayName: 'Media IDs',
		name: 'mediaIds',
		type: 'string',
		default: '',
		displayOptions: show(DOCUMENT_OPERATIONS),
		description: 'Comma-separated media IDs, for example from Media → Import From URL',
		routing: { send: { type: 'body', property: 'mediaIds', value: splitIds } },
	},
	{
		displayName: 'Planned Time',
		name: 'scheduledAt',
		type: 'string',
		default: '',
		placeholder: '2026-12-20T09:00:00Z',
		displayOptions: show(DOCUMENT_OPERATIONS),
		description:
			'ISO 8601 time to save on the draft, or empty for none. Saving a time does not publish.',
		routing: {
			send: { type: 'body', property: 'scheduledAt', value: '={{ $value === "" ? null : $value }}' },
		},
	},
	{
		displayName: 'Additional Fields',
		name: 'documentFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: show(DOCUMENT_OPERATIONS),
		options: [
			{
				displayName: 'Stagger Minutes',
				name: 'staggerMinutes',
				type: 'number',
				default: 0,
				typeOptions: { minValue: 0, maxValue: 120 },
				description:
					"Minutes between each account's delivery. The first account publishes at the planned time.",
				routing: { send: { type: 'body', property: 'staggerMinutes' } },
			},
		],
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
				displayName: 'Per-Account Overrides',
				name: 'overrides',
				type: 'json',
				default: '[\n  {\n    "channelId": "",\n    "caption": "",\n    "settings": {}\n  }\n]',
				description:
					'A different caption or settings for some accounts: each entry has channelId and an optional caption and settings',
				routing: { send: { type: 'body', property: 'overrides', value: parseJson } },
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

	// Create Many Drafts, Import Drafts
	{
		displayName: 'Drafts',
		name: 'posts',
		type: 'json',
		required: true,
		default: '[\n  {\n    "caption": "",\n    "channelIds": []\n  }\n]',
		displayOptions: show(['createMany']),
		description:
			'Up to 20 drafts, each with caption and channelIds, plus any optional Create Draft field (title, mediaIds, scheduledAt, timezone, overrides)',
		routing: { send: { type: 'body', property: 'posts', value: parseJson } },
	},
	{
		displayName: 'Drafts',
		name: 'documents',
		type: 'json',
		required: true,
		default:
			'[\n  {\n    "title": "",\n    "caption": "",\n    "timezone": "Europe/London",\n    "scheduledAt": null,\n    "mediaIds": [],\n    "targets": []\n  }\n]',
		displayOptions: show(['import']),
		description:
			'Up to 50 full drafts, each with title, caption, timezone, scheduledAt, mediaIds and targets as in Create Draft From Document',
		routing: { send: { type: 'body', property: 'posts', value: parseJson } },
	},

	// Import From Feed
	{
		displayName: 'Articles',
		name: 'entries',
		type: 'json',
		required: true,
		default: '[\n  {\n    "identity": "id:",\n    "title": "",\n    "link": "https://"\n  }\n]',
		displayOptions: show(['importFromFeed']),
		description:
			'Up to 50 articles, each with identity, title and link. Identity is the RSS guid or Atom ID after the prefix shown, or link: plus the article URL when the feed has none. Link is the exact HTTPS article URL. No URL is fetched.',
		routing: { send: { type: 'body', property: 'entries', value: parseJson } },
	},
	{
		displayName: 'Additional Fields',
		name: 'feedFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: show(['importFromFeed']),
		description: 'Set Queue Revision to append the new drafts to the saved posting queue',
		options: automationReferences,
	},

	// Plan Times
	{
		displayName: 'Mode',
		name: 'planMode',
		type: 'options',
		options: [
			{ name: 'Save Times', value: 'save' },
			{ name: 'Clear Times', value: 'clear' },
		],
		default: 'save',
		displayOptions: show(['plan']),
		routing: {
			send: {
				type: 'body',
				property: 'clearPlannedDates',
				value: '={{ $value === "clear" ? true : undefined }}',
			},
		},
	},
	{
		displayName: 'Drafts',
		name: 'planItems',
		type: 'json',
		required: true,
		default: '[\n  {\n    "id": "",\n    "revision": 1,\n    "scheduledAt": "2026-12-20T09:00:00Z"\n  }\n]',
		displayOptions: show(['plan']),
		description:
			'Up to 20 drafts, each with the post ID and revision, plus scheduledAt when saving times (an ISO time, or one from Rhythm → Preview Times)',
		routing: { send: { type: 'body', property: 'items', value: parseJson } },
	},
	{
		displayName: 'Timezone',
		name: 'planTimezone',
		type: 'string',
		required: true,
		default: '',
		placeholder: 'Europe/London',
		displayOptions: { show: { resource: ['post'], operation: ['plan'], planMode: ['save'] } },
		routing: { send: { type: 'body', property: 'timezone' } },
	},
	{
		displayName: 'Additional Fields',
		name: 'planFields',
		type: 'collection',
		placeholder: 'Add Field',
		default: {},
		displayOptions: { show: { resource: ['post'], operation: ['plan'], planMode: ['save'] } },
		description:
			'To apply a rhythm, set its ID and revision. To use the saved posting queue, set Queue Revision.',
		options: automationReferences,
	},

	// Schedule Many
	{
		displayName: 'Drafts',
		name: 'scheduleItems',
		type: 'json',
		required: true,
		default: POST_REVISIONS_EXAMPLE,
		displayOptions: show(['scheduleMany']),
		description: 'Up to 20 drafts, each with the post ID and the revision you are scheduling',
		routing: { send: { type: 'body', property: 'items', value: parseJson } },
	},

	// Add to Queue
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
