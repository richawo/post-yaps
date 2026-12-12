import type { INodeProperties } from 'n8n-workflow';
import { omitEmpty, operationField } from '../shared';

export const progressDescription: INodeProperties[] = [
	operationField(
		'progress',
		[
			{
				name: 'Get',
				value: 'get',
				action: 'Get posting progress',
				description: 'Weekly goals, posting streak, level and badges',
				routing: { request: { method: 'GET', url: '/progress' } },
			},
		],
		'get',
	),
	{
		displayName: 'Timezone',
		name: 'timezone',
		type: 'string',
		default: '',
		placeholder: 'Europe/London',
		displayOptions: { show: { resource: ['progress'], operation: ['get'] } },
		description: 'IANA timezone that sets where the week starts',
		routing: { send: { type: 'query', property: 'timezone', value: omitEmpty } },
	},
];
