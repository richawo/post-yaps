import type {
	IAuthenticateGeneric,
	ICredentialTestRequest,
	ICredentialType,
	Icon,
	INodeProperties,
} from 'n8n-workflow';

export class PostYapsApi implements ICredentialType {
	name = 'postYapsApi';

	displayName = 'Post Yaps API';

	icon: Icon = { light: 'file:../icons/post-yaps.svg', dark: 'file:../icons/post-yaps.svg' };

	documentationUrl = 'https://post.yaps.ai/docs/authentication/';

	properties: INodeProperties[] = [
		{
			displayName: 'Automation Key',
			name: 'apiKey',
			type: 'string',
			typeOptions: { password: true },
			required: true,
			default: '',
			description:
				'Create one in Post Yaps under Settings, Automation access. Choose only the permissions this workflow needs.',
		},
	];

	authenticate: IAuthenticateGeneric = {
		type: 'generic',
		properties: {
			headers: {
				Authorization: '=Bearer {{$credentials.apiKey}}',
			},
		},
	};

	test: ICredentialTestRequest = {
		request: {
			baseURL: 'https://post.yaps.ai/api/v1',
			url: '/workspace',
		},
	};
}
