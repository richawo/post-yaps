import { randomUUID } from 'crypto';
import {
	NodeApiError,
	type IDataObject,
	type IExecuteSingleFunctions,
	type IHttpRequestOptions,
	type IN8nHttpFullResponse,
	type INodeExecutionData,
	type INodeProperties,
	type INodePropertyOptions,
	type INodePropertyTypeOptions,
	type JsonObject,
} from 'n8n-workflow';

/**
 * The API explains a refused request as `{ "error": "..." }`. n8n only reads a
 * `message` field, so without this a user or AI agent sees just "Bad request".
 */
export async function throwApiError(
	this: IExecuteSingleFunctions,
	items: INodeExecutionData[],
	response: IN8nHttpFullResponse,
): Promise<INodeExecutionData[]> {
	if (response.statusCode < 400) return items;
	const body = (
		response.body && typeof response.body === 'object' ? response.body : {}
	) as JsonObject;
	throw new NodeApiError(this.getNode(), body, {
		message: typeof body.error === 'string' ? body.error : undefined,
		description: `Post Yaps API returned HTTP ${response.statusCode}`,
		httpCode: String(response.statusCode),
	});
}

/** Adds API error reporting to every operation of the node. */
export const withApiErrors = (properties: INodeProperties[]): INodeProperties[] =>
	properties.map((property) =>
		property.name !== 'operation'
			? property
			: {
					...property,
					options: (property.options as INodePropertyOptions[]).map((option) => ({
						...option,
						routing: {
							...option.routing,
							request: { ...option.routing?.request, ignoreHttpStatusErrors: true },
							output: {
								...option.routing?.output,
								postReceive: [throwApiError, ...(option.routing?.output?.postReceive ?? [])],
							},
						},
					})),
				},
	);

/**
 * Creating and scheduling require an Idempotency-Key. A fresh UUID per request
 * means a retried node run is a new request; scheduling stays safe because the
 * API refuses to schedule a revision twice.
 */
export async function addIdempotencyKey(
	this: IExecuteSingleFunctions,
	requestOptions: IHttpRequestOptions,
): Promise<IHttpRequestOptions> {
	requestOptions.headers = { ...requestOptions.headers, 'Idempotency-Key': randomUUID() };
	return requestOptions;
}

/**
 * Some endpoints need a JSON body even when no field is set, for example `{}`
 * for media trash and restore. Fields set by parameters win over the defaults.
 * n8n's HTTP layer drops an empty object body, so an empty body is sent as the
 * JSON text `{}`.
 */
export const withBodyDefaults = (defaults: IDataObject) =>
	async function (
		this: IExecuteSingleFunctions,
		requestOptions: IHttpRequestOptions,
	): Promise<IHttpRequestOptions> {
		const body = { ...defaults, ...((requestOptions.body ?? {}) as IDataObject) };
		requestOptions.body = Object.keys(body).length ? body : '{}';
		return requestOptions;
	};

/** Comma- or newline-separated ids from a text field. */
export const splitIds = '={{ String($value).split(/[\\s,]+/).filter(Boolean) }}';

/** A JSON parameter sent as parsed JSON, whether typed as text or set by an expression. */
export const parseJson = '={{ typeof $value === "string" ? JSON.parse($value) : $value }}';

/** Leaves an empty optional field out of the request. */
export const omitEmpty = '={{ $value === "" ? undefined : $value }}';

/** `/base/{id}/suffix` with the named parameter URL-encoded. */
export const idUrl = (base: string, parameter: string, suffix = '') =>
	`=${base}/{{ encodeURIComponent($parameter.${parameter}) }}${suffix}`;

/** The operation selector for one resource. */
export const operationField = (
	resource: string,
	options: INodeProperties['options'],
	defaultValue: string,
): INodeProperties => ({
	displayName: 'Operation',
	name: 'operation',
	type: 'options',
	noDataExpression: true,
	displayOptions: { show: { resource: [resource] } },
	options,
	default: defaultValue,
});

/** displayOptions for fields of the given operations of one resource. */
export const showFor = (resource: string) => (operation: string[]) => ({
	show: { resource: [resource], operation },
});

/** A required revision number, sent in the body. */
export const revisionField = (
	displayOptions: INodeProperties['displayOptions'],
	description: string,
	minValue = 1,
): INodeProperties => ({
	displayName: 'Revision',
	name: 'revision',
	type: 'number',
	required: true,
	default: minValue,
	typeOptions: { minValue },
	displayOptions,
	description,
	routing: { send: { type: 'body', property: 'revision' } },
});

/** A page size sent as the `limit` query parameter. */
export const limitField = (
	displayOptions: INodeProperties['displayOptions'],
	maxValue: number,
	maxResults = false,
): INodeProperties => ({
	displayName: 'Limit',
	name: 'limit',
	type: 'number',
	default: 50,
	typeOptions: { minValue: 1, maxValue },
	displayOptions,
	description: 'Max number of results to return',
	routing: {
		send: { type: 'query', property: 'limit' },
		...(maxResults ? { output: { maxResults: '={{ $value }}' } } : {}),
	},
});

/** Account choices loaded from GET /channels, for multiOptions fields. */
export const accountOptions: INodePropertyTypeOptions = {
	loadOptions: {
		routing: {
			request: { method: 'GET', url: '/channels' },
			output: {
				postReceive: [
					{ type: 'rootProperty', properties: { property: 'channels' } },
					{ type: 'filter', properties: { pass: '={{ !$responseItem.disabled }}' } },
					{
						type: 'setKeyValue',
						properties: {
							name: '={{ $responseItem.name + " (" + $responseItem.platform + ")" }}',
							value: '={{ $responseItem.id }}',
						},
					},
					{ type: 'sort', properties: { key: 'name' } },
				],
			},
		},
	},
};
