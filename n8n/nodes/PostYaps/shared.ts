import { randomUUID } from 'crypto';
import type { IExecuteSingleFunctions, IHttpRequestOptions } from 'n8n-workflow';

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

/** Comma- or newline-separated ids from a text field. */
export const splitIds = '={{ String($value).split(/[\\s,]+/).filter(Boolean) }}';
