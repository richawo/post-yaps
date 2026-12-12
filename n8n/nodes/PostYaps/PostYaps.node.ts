import { NodeConnectionTypes, type INodeType, type INodeTypeDescription } from 'n8n-workflow';
import { postDescription } from './resources/post';
import { accountDescription } from './resources/account';
import { deliveryDescription } from './resources/delivery';
import { mediaDescription } from './resources/media';
import { workspaceDescription } from './resources/workspace';

export class PostYaps implements INodeType {
	description: INodeTypeDescription = {
		displayName: 'Post Yaps',
		name: 'postYaps',
		icon: { light: 'file:../../icons/post-yaps.svg', dark: 'file:../../icons/post-yaps.svg' },
		group: ['output'],
		version: 1,
		subtitle: '={{ $parameter["operation"] + ": " + $parameter["resource"] }}',
		description:
			'Draft, schedule and publish social posts to LinkedIn, X, TikTok, Instagram, Pinterest, YouTube and more',
		defaults: {
			name: 'Post Yaps',
		},
		usableAsTool: true,
		inputs: [NodeConnectionTypes.Main],
		outputs: [NodeConnectionTypes.Main],
		credentials: [
			{
				name: 'postYapsApi',
				required: true,
			},
		],
		requestDefaults: {
			baseURL: 'https://post.yaps.ai/api/v1',
			headers: {
				Accept: 'application/json',
				'Content-Type': 'application/json',
			},
		},
		properties: [
			{
				displayName: 'Resource',
				name: 'resource',
				type: 'options',
				noDataExpression: true,
				options: [
					{ name: 'Account', value: 'account' },
					{ name: 'Delivery', value: 'delivery' },
					{ name: 'Media', value: 'media' },
					{ name: 'Post', value: 'post' },
					{ name: 'Workspace', value: 'workspace' },
				],
				default: 'post',
			},
			...postDescription,
			...accountDescription,
			...deliveryDescription,
			...mediaDescription,
			...workspaceDescription,
		],
	};
}
