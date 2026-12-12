import type { INodeProperties } from 'n8n-workflow';
import { operationField } from '../shared';

export const accountDescription: INodeProperties[] = [
	operationField(
		'account',
		[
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
		'getAll',
	),
];
