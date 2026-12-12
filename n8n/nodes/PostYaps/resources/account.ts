import type { INodeProperties } from 'n8n-workflow';
import { idUrl, limitField, omitEmpty, operationField, showFor } from '../shared';

const show = showFor('account');
const accountUrl = (suffix: string) => idUrl('/channels', 'accountId', suffix);

export const accountDescription: INodeProperties[] = [
	operationField(
		'account',
		[
			{
				name: 'Get Feed',
				value: 'getFeed',
				action: 'Get posts published to an account',
				description:
					'Posts published to one account through Post Yaps, newest first, with their latest metrics',
				routing: { request: { method: 'GET', url: accountUrl('/feed') } },
			},
			{
				name: 'Get Many',
				value: 'getAll',
				action: 'Get many accounts',
				routing: {
					request: { method: 'GET', url: '/channels' },
					output: { postReceive: [{ type: 'rootProperty', properties: { property: 'channels' } }] },
				},
			},
			{
				name: 'Get Pinterest Boards',
				value: 'getPinterestBoards',
				action: 'Get the boards of a Pinterest account',
				routing: { request: { method: 'GET', url: accountUrl('/pinterest-boards') } },
			},
			{
				name: 'Get Settings',
				value: 'getSettings',
				action: 'Get the settings of an account',
				description: 'Account settings, including the live TikTok handle and available audiences',
				routing: { request: { method: 'GET', url: accountUrl('/settings') } },
			},
		],
		'getAll',
	),
	{
		displayName: 'Account ID',
		name: 'accountId',
		type: 'string',
		required: true,
		default: '',
		displayOptions: show(['getFeed', 'getPinterestBoards', 'getSettings']),
		description: 'The ID field of Account → Get Many',
	},
	limitField(show(['getFeed']), 50),
	{
		displayName: 'Cursor',
		name: 'cursor',
		type: 'string',
		default: '',
		displayOptions: show(['getFeed']),
		description: 'The nextCursor of the previous page. Leave empty for the first page.',
		routing: { send: { type: 'query', property: 'cursor', value: omitEmpty } },
	},
	{
		displayName: 'Bookmark',
		name: 'bookmark',
		type: 'string',
		default: '',
		displayOptions: show(['getPinterestBoards']),
		description: 'The bookmark of the previous page. Leave empty for the first page.',
		routing: { send: { type: 'query', property: 'bookmark', value: omitEmpty } },
	},
];
