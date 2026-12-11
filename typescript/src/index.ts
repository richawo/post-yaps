import { createClient, createConfig, type Client } from "./generated/client/index.js";
import * as api from "./generated/sdk.gen.js";
import type * as T from "./generated/types.gen.js";

export type * from "./generated/types.gen.js";
export { verifyWebhook, WebhookVerificationError, type WebhookEvent, type DeliveryWebhookEvent, type AccountWebhookEvent, type TestWebhookEvent } from "./webhooks.js";

export const DEFAULT_BASE_URL = "https://post.yaps.ai/api/v1";

export interface PostYapsOptions {
  /** An integration key (mill_...). Defaults to the POST_YAPS_API_KEY environment variable. */
  apiKey?: string;
  baseUrl?: string;
  /** Retries for rate limits, server errors and network failures on safe requests. Default 2. */
  maxRetries?: number;
  /** Longest Retry-After the client will wait before giving up and returning the 429. Default 60 seconds. */
  maxRetryDelayMs?: number;
  fetch?: typeof fetch;
}

/** Pass your own key to retry a request whose outcome you did not see. */
export interface IdempotencyOptions {
  idempotencyKey?: string;
}

/** A non-2xx response. `body.error` says what went wrong and what to do next. */
export class PostYapsError extends Error {
  readonly status: number;
  readonly body: T.Error | undefined;
  readonly issues: T.Issue[] | undefined;
  /** Seconds to wait, from Retry-After on 429 responses. */
  readonly retryAfter: number | undefined;
  /** The key this request was sent with. Reuse it to retry the same request safely. */
  readonly idempotencyKey: string | undefined;
  constructor(response: Response, body: unknown, idempotencyKey?: string) {
    const error = body && typeof body === "object" && typeof (body as T.Error).error === "string" ? (body as T.Error) : undefined;
    super(error?.error ?? `Post Yaps returned HTTP ${response.status}.`);
    this.name = "PostYapsError";
    this.status = response.status;
    this.body = error;
    this.issues = error?.issues;
    const retryAfter = Number(response.headers.get("retry-after"));
    this.retryAfter = Number.isFinite(retryAfter) && retryAfter >= 0 ? retryAfter : undefined;
    this.idempotencyKey = idempotencyKey;
  }
}

const sleep = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

/**
 * Retries only requests that are safe to repeat: reads, and writes that carry an
 * Idempotency-Key (the server replays the original result). Anything else, such
 * as caption suggestions or AI images, could consume quota twice, so it is never
 * retried automatically.
 */
export function retryingFetch(fetchImpl: typeof fetch, maxRetries: number, maxRetryDelayMs: number): typeof fetch {
  return (async (input: RequestInfo | URL, init?: RequestInit) => {
    const request = new Request(input, init);
    const safe = request.method === "GET" || request.method === "HEAD" || request.headers.has("idempotency-key");
    for (let attempt = 0; ; attempt++) {
      const backoff = Math.min(8000, 500 * 2 ** attempt) * (0.5 + Math.random() / 2);
      let response: Response;
      try {
        response = await fetchImpl(request.clone());
      } catch (error) {
        if (!safe || attempt >= maxRetries) throw error;
        await sleep(backoff);
        continue;
      }
      const retryable = response.status === 429 || (response.status >= 500 && response.status !== 501);
      if (!safe || !retryable || attempt >= maxRetries) return response;
      const header = Number(response.headers.get("retry-after"));
      const wait = Number.isFinite(header) && header >= 0 ? header * 1000 : backoff;
      if (wait > maxRetryDelayMs) return response;
      await response.body?.cancel();
      await sleep(wait);
    }
  }) as typeof fetch;
}

type Outcome = { data?: unknown; error?: unknown; response?: Response };
type Data<R extends Outcome> = Exclude<R["data"], undefined>;
const newKey = (options?: IdempotencyOptions) => options?.idempotencyKey ?? crypto.randomUUID();

export class PostYaps {
  /** The generated client, for calling an operation directly with full control. */
  readonly client: Client;

  constructor(options: PostYapsOptions = {}) {
    const apiKey = options.apiKey ?? (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env?.POST_YAPS_API_KEY;
    if (!apiKey) throw new Error("Pass apiKey or set POST_YAPS_API_KEY. Create a key in Post Yaps under Settings → Automation access.");
    this.client = createClient(
      createConfig({
        baseUrl: options.baseUrl ?? DEFAULT_BASE_URL,
        headers: { Authorization: `Bearer ${apiKey}` },
        fetch: retryingFetch(options.fetch ?? globalThis.fetch, options.maxRetries ?? 2, options.maxRetryDelayMs ?? 60_000),
      }),
    );
  }

  private async run<R extends Outcome>(pending: Promise<R>, idempotencyKey?: string): Promise<Data<R>> {
    const { data, error, response } = await pending;
    if (!response || !response.ok || error !== undefined) throw new PostYapsError(response ?? new Response(null, { status: 0 }), error, idempotencyKey);
    return data as Data<R>;
  }

  private keyed<R extends Outcome>(options: IdempotencyOptions | undefined, send: (headers: { "Idempotency-Key": string }) => Promise<R>) {
    const key = newKey(options);
    return this.run(send({ "Idempotency-Key": key }), key);
  }

  /** Orientation: accounts with their platform rules, key permissions, policy and limits. Start here. */
  workspace = {
    get: () => this.run(api.getWorkspace({ client: this.client })),
  };

  /** Setup steps, who must do each one, and links for the owner to connect accounts. */
  setup = {
    get: () => this.run(api.getSetup({ client: this.client })),
    connectLink: (query: T.GetSetupConnectData["query"]) => this.run(api.getSetupConnect({ client: this.client, query })),
    /** Save what the user said about how they want to use Post Yaps. Never publishes. */
    saveAnswers: (body: T.PutOnboardingData["body"]) => this.run(api.putOnboarding({ client: this.client, body })),
    /** Read a public website for brand name, description, colours, logo and linked accounts. Saves nothing. */
    brand: (url: string) => this.run(api.getOnboardingBrand({ client: this.client, query: { url } })),
  };

  allowance = {
    /** This month's posts. Pass postIds, channelIds or targets to see what scheduling would add. */
    forecast: (body?: T.PostAllowanceForecastData["body"]) =>
      body === undefined ? this.run(api.getAllowanceForecast({ client: this.client })) : this.run(api.postAllowanceForecast({ client: this.client, body })),
  };

  channels = {
    list: () => this.run(api.getChannels({ client: this.client })),
    settings: (id: string) => this.run(api.getChannelsIdSettings({ client: this.client, path: { id } })),
    pinterestBoards: (id: string, query?: T.GetChannelsIdPinterestBoardsData["query"]) => this.run(api.getChannelsIdPinterestBoards({ client: this.client, path: { id }, query })),
    /** Posts Post Yaps published to this account, newest first, with their latest metrics. */
    feed: (id: string, query?: T.GetChannelsIdFeedData["query"]) => this.run(api.getChannelsIdFeed({ client: this.client, path: { id }, query })),
  };

  posts = {
    list: (query?: T.GetPostsData["query"]) => this.run(api.getPosts({ client: this.client, query })),
    get: (id: string) => this.run(api.getPostsId({ client: this.client, path: { id } })),
    /** Create a draft from a caption and channel ids. The result lists issues to resolve before scheduling. */
    quick: (body: T.PostPostsQuickData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsQuick({ client: this.client, body, headers })),
    quickBatch: (body: T.PostPostsQuickBatchData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsQuickBatch({ client: this.client, body, headers })),
    /** Create a draft from a full content document. */
    create: (body: T.PostPostsData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPosts({ client: this.client, body, headers })),
    /** Replace a draft at its current revision. */
    update: (id: string, body: T.PutPostsIdData["body"]) => this.run(api.putPostsId({ client: this.client, path: { id }, body })),
    import: (body: T.PostPostsImportData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsImport({ client: this.client, body, headers })),
    feedImport: (body: T.PostPostsFeedImportData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsFeedImport({ client: this.client, body, headers })),
    /** Save or clear planned times. Does not schedule. */
    plan: (body: T.PostPostsPlanData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsPlan({ client: this.client, body, headers })),
    /** Schedule one draft at its saved time. Publishes to real accounts: get the user's explicit approval first. */
    schedule: (id: string, body: T.PostPostsIdScheduleData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsIdSchedule({ client: this.client, path: { id }, body, headers })),
    /** Schedule one draft at the next free rhythm slot. Publishes to real accounts: get the user's explicit approval first. */
    queue: (id: string, body: T.PostPostsIdQueueData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsIdQueue({ client: this.client, path: { id }, body, headers })),
    scheduleBatch: (body: T.PostPostsScheduleBatchData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.postPostsScheduleBatch({ client: this.client, body, headers })),
    preflight: (id: string) => this.run(api.getPostsIdPreflight({ client: this.client, path: { id } })),
    analytics: (id: string) => this.run(api.getPostsIdAnalytics({ client: this.client, path: { id } })),
    archive: (id: string, body: T.PostPostsIdArchiveData["body"]) => this.run(api.postPostsIdArchive({ client: this.client, path: { id }, body })),
    restore: (id: string, body: T.PostPostsIdRestoreData["body"]) => this.run(api.postPostsIdRestore({ client: this.client, path: { id }, body })),
    /** Ask a workspace owner to approve this exact revision in the Post Yaps app. */
    requestReview: (id: string, body: T.PostPostsIdReviewData["body"]) => this.run(api.postPostsIdReview({ client: this.client, path: { id }, body })),
  };

  reviews = {
    list: (query?: T.GetReviewsData["query"]) => this.run(api.getReviews({ client: this.client, query })),
  };

  deliveries = {
    get: (id: string) => this.run(api.getDeliveriesId({ client: this.client, path: { id } })),
    cancel: (id: string) => this.run(api.postDeliveriesIdCancel({ client: this.client, path: { id } })),
    reschedule: (id: string, body: T.PostDeliveriesIdRescheduleData["body"]) => this.run(api.postDeliveriesIdReschedule({ client: this.client, path: { id }, body })),
  };

  rhythms = {
    list: () => this.run(api.getRhythms({ client: this.client })),
    save: (id: string, body: T.PutRhythmsIdData["body"]) => this.run(api.putRhythmsId({ client: this.client, path: { id }, body })),
    archive: (id: string, body: T.PostRhythmsIdArchiveData["body"]) => this.run(api.postRhythmsIdArchive({ client: this.client, path: { id }, body })),
    preview: (id: string, query: T.GetRhythmsIdPreviewData["query"]) => this.run(api.getRhythmsIdPreview({ client: this.client, path: { id }, query })),
  };

  postingQueue = {
    get: () => this.run(api.getPostingQueue({ client: this.client })),
    save: (body: T.PutPostingQueueData["body"], options?: IdempotencyOptions) => this.keyed(options, (headers) => api.putPostingQueue({ client: this.client, body, headers })),
  };

  media = {
    list: (query?: T.GetMediaData["query"]) => this.run(api.getMedia({ client: this.client, query })),
    /** Import a JPEG, PNG or WebP image (up to 20 MB) from a public https URL. */
    fromUrl: (body: T.PostMediaFromUrlData["body"]) => this.run(api.postMediaFromUrl({ client: this.client, body })),
    generate: (body: T.PostMediaGenerateData["body"]) => this.run(api.postMediaGenerate({ client: this.client, body })),
    aiUsage: () => this.run(api.getMediaAiUsage({ client: this.client })),
    trash: (id: string) => this.run(api.postMediaIdTrash({ client: this.client, path: { id }, body: {} })),
    restore: (id: string) => this.run(api.postMediaIdRestore({ client: this.client, path: { id }, body: {} })),
    download: (id: string) => this.run(api.getMediaIdFile({ client: this.client, path: { id }, parseAs: "blob" })) as Promise<Blob>,
    /**
     * Upload a file in one call: starts a multipart upload, sends each part and
     * completes it. Width and height (and duration for video) are required.
     */
    upload: async (file: Blob, details: Omit<T.PostMediaData["body"], "bytes" | "mime"> & { mime?: T.PostMediaData["body"]["mime"] }) => {
      const mime = details.mime ?? (file.type as T.PostMediaData["body"]["mime"]);
      const started = (await this.run(api.postMedia({ client: this.client, body: { ...details, mime, bytes: file.size } }))) as { id: string; chunkSize: number };
      for (let start = 0, part = 1; start < file.size; start += started.chunkSize, part++) {
        await this.run(api.putMediaIdPartsNumber({ client: this.client, path: { id: started.id, number: part }, body: file.slice(start, start + started.chunkSize) }));
      }
      return this.run(api.postMediaIdComplete({ client: this.client, path: { id: started.id } }));
    },
  };

  stock = {
    search: (query: T.GetStockData["query"]) => this.run(api.getStock({ client: this.client, query })),
  };

  captions = {
    /** Draft or rewrite a caption. Consumes one daily suggestion and is never retried automatically. */
    assist: (body: T.PostCaptionsAssistData["body"]) => this.run(api.postCaptionsAssist({ client: this.client, body })),
    usage: () => this.run(api.getCaptionsUsage({ client: this.client })),
  };

  insights = {
    get: (query?: T.GetInsightsData["query"]) => this.run(api.getInsights({ client: this.client, query })),
    history: (query: T.GetInsightsHistoryData["query"]) => this.run(api.getInsightsHistory({ client: this.client, query })),
  };

  progress = {
    get: (query?: T.GetProgressData["query"]) => this.run(api.getProgress({ client: this.client, query })),
  };

  webhooks = {
    list: () => this.run(api.getWebhooks({ client: this.client })),
    /** The returned `secret` is shown only once. Store it to verify deliveries with verifyWebhook. */
    create: (body: T.PostWebhooksData["body"]) => this.run(api.postWebhooks({ client: this.client, body })),
    delete: (id: string) => this.run(api.deleteWebhooksId({ client: this.client, path: { id } })),
    test: (id: string) => this.run(api.postWebhooksIdTest({ client: this.client, path: { id } })),
    deliveries: (id: string) => this.run(api.getWebhooksIdDeliveries({ client: this.client, path: { id } })),
  };
}
