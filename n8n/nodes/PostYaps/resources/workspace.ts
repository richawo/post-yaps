import type { INodeProperties } from 'n8n-workflow';
import { operationField } from '../shared';

export const workspaceDescription: INodeProperties[] = [
	operationField(
		'workspace',
		[
			{
				name: 'Get',
				value: 'get',
				action: 'Get the workspace',
				description: 'Accounts with their platform rules, what this key may do, and limits',
				routing: { request: { method: 'GET', url: '/workspace' } },
			},
		],
		'get',
	),
];
