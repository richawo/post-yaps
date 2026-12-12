import { NodeConnectionTypes, type INodeType, type INodeTypeDescription } from 'n8n-workflow';
import { accountDescription } from './resources/account';
import { allowanceDescription } from './resources/allowance';
import { captionDescription } from './resources/caption';
import { deliveryDescription } from './resources/delivery';
import { insightDescription } from './resources/insight';
import { mediaDescription } from './resources/media';
import { postDescription } from './resources/post';
import { postingQueueDescription } from './resources/postingQueue';
import { progressDescription } from './resources/progress';
import { reviewDescription } from './resources/review';
import { rhythmDescription } from './resources/rhythm';
import { setupDescription } from './resources/setup';
import { stockPhotoDescription } from './resources/stockPhoto';
import { webhookDescription } from './resources/webhook';
import { workspaceDescription } from './resources/workspace';
import { withApiErrors } from './shared';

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
		properties: withApiErrors([
			{
				displayName: 'Resource',
				name: 'resource',
				type: 'options',
				noDataExpression: true,
				options: [
					{ name: 'Account', value: 'account' },
					{ name: 'Allowance', value: 'allowance' },
					{ name: 'Caption', value: 'caption' },
					{ name: 'Delivery', value: 'delivery' },
					{ name: 'Insight', value: 'insight' },
					{ name: 'Media', value: 'media' },
					{ name: 'Post', value: 'post' },
					{ name: 'Posting Queue', value: 'postingQueue' },
					{ name: 'Progress', value: 'progress' },
					{ name: 'Review', value: 'review' },
					{ name: 'Rhythm', value: 'rhythm' },
					{ name: 'Setup', value: 'setup' },
					{ name: 'Stock Photo', value: 'stockPhoto' },
					{ name: 'Webhook', value: 'webhook' },
					{ name: 'Workspace', value: 'workspace' },
				],
				default: 'post',
			},
			...accountDescription,
			...allowanceDescription,
			...captionDescription,
			...deliveryDescription,
			...insightDescription,
			...mediaDescription,
			...postDescription,
			...postingQueueDescription,
			...progressDescription,
			...reviewDescription,
			...rhythmDescription,
			...setupDescription,
			...stockPhotoDescription,
			...webhookDescription,
			...workspaceDescription,
		]),
	};
}
