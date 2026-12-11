# frozen_string_literal: true

require "json"
require "net/http"
require "openssl"
require "securerandom"
require "uri"

require_relative "post_yaps/version"
require_relative "post_yaps/resources"

# The official Ruby client for the Post Yaps API.
#
#   client = PostYaps::Client.new # reads POST_YAPS_API_KEY
#   channels = client.channels.list["channels"]
#   draft = client.posts.quick({ caption: "Dark mode is here.", channelIds: [channels[0]["id"]] })
#
# Calls that create or schedule send an Idempotency-Key, and retries reuse it,
# so a lost response never creates a duplicate.
module PostYaps
  DEFAULT_BASE_URL = "https://post.yaps.ai/api/v1"

  # A non-2xx response. #message says what went wrong and what to do next.
  class Error < StandardError
    attr_reader :status, :body, :issues, :retry_after, :idempotency_key

    def initialize(status, body, retry_after: nil, idempotency_key: nil)
      @status = status
      @body = body
      @issues = body.is_a?(Hash) && body["issues"].is_a?(Array) ? body["issues"] : []
      @retry_after = retry_after
      @idempotency_key = idempotency_key
      super(body.is_a?(Hash) && body["error"].is_a?(String) ? body["error"] : "Post Yaps returned HTTP #{status}.")
    end
  end

  class WebhookVerificationError < StandardError; end

  # A response from a transport: status, lower-case header hash, body string.
  Response = Struct.new(:status, :headers, :body)

  class Client
    include ResourceAccessors

    # transport: optional callable (method, url, headers, body) -> PostYaps::Response, for tests.
    def initialize(api_key: ENV["POST_YAPS_API_KEY"], base_url: DEFAULT_BASE_URL, max_retries: 2, max_retry_delay: 60, timeout: 60, transport: nil)
      raise ArgumentError, "Pass api_key or set POST_YAPS_API_KEY. Create a key in Post Yaps under Settings, Automation access." if api_key.nil? || api_key.empty?

      @api_key = api_key
      @base_url = base_url.chomp("/")
      @max_retries = max_retries
      @max_retry_delay = max_retry_delay
      @timeout = timeout
      @transport = transport || method(:net_http)
    end

    # Calls any operation. Prefer the resource methods, such as client.posts.quick.
    def request(method, template, path: nil, body: nil, query: nil, keyed: false, idempotency_key: nil, raw: false, raw_body: false)
      url = @base_url + template.gsub(/\{(\w+)\}/) { URI.encode_www_form_component(path.fetch(Regexp.last_match(1).to_sym).to_s).gsub("+", "%20") }
      pairs = (query || {}).reject { |_, value| value.nil? }.map { |key, value| [key.to_s, value.is_a?(Array) ? value.join(",") : value.to_s] }
      url += "?#{URI.encode_www_form(pairs)}" unless pairs.empty?

      headers = { "Authorization" => "Bearer #{@api_key}", "Accept" => "application/json", "User-Agent" => "post-yaps-ruby/#{VERSION}" }
      payload = nil
      if raw_body
        payload = body
        headers["Content-Type"] = "application/octet-stream"
      elsif !body.nil?
        payload = JSON.generate(body)
        headers["Content-Type"] = "application/json"
      end
      key = keyed ? (idempotency_key || SecureRandom.uuid) : nil
      headers["Idempotency-Key"] = key if key
      # Only reads and keyed writes are safe to repeat: the server replays a keyed write's original result.
      safe = %w[GET HEAD].include?(method) || !key.nil?

      attempt = 0
      loop do
        backoff = [8.0, 0.5 * (2**attempt)].min * (0.5 + (rand / 2))
        begin
          response = @transport.call(method, url, headers, payload)
        rescue IOError, SystemCallError, Timeout::Error, OpenSSL::SSL::SSLError
          raise unless safe && attempt < @max_retries

          sleep backoff
          attempt += 1
          next
        end
        if response.status < 400
          return response.body if raw
          return {} if response.body.nil? || response.body.empty?

          return JSON.parse(response.body)
        end
        retry_after = Float(response.headers["retry-after"], exception: false)
        retryable = response.status == 429 || (response.status >= 500 && response.status != 501)
        wait = retry_after || backoff
        if safe && retryable && attempt < @max_retries && wait <= @max_retry_delay
          sleep wait
          attempt += 1
          next
        end
        parsed = begin
          JSON.parse(response.body)
        rescue JSON::ParserError, TypeError
          nil
        end
        raise Error.new(response.status, parsed, retry_after: retry_after, idempotency_key: key)
      end
    end

    # Uploads a file in one call: starts a multipart upload, sends each part and completes it.
    # details: mime, width and height (and duration for video/mp4).
    def upload(data, details)
      started = media.start_upload({ bytes: data.bytesize }.merge(details))
      size = [started.fetch("chunkSize", data.bytesize).to_i, 1].max
      (0...data.bytesize).step(size).each_with_index do |start, index|
        media.upload_part(started["id"], (index + 1).to_s, data.byteslice(start, size))
      end
      media.complete_upload(started["id"])
    end

    private

    def net_http(method, url, headers, body)
      uri = URI(url)
      request = Net::HTTPGenericRequest.new(method, !body.nil?, true, uri.request_uri, headers)
      request.body = body unless body.nil?
      response = Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https", open_timeout: @timeout, read_timeout: @timeout) { |http| http.request(request) }
      Response.new(response.code.to_i, response.each_header.to_h, response.body.to_s)
    end
  end

  # Checks Post-Yaps-Signature (v1= plus the hex HMAC-SHA256 of "<timestamp>.<raw body>",
  # keyed with the whole whsec_ secret) and the timestamp, then returns the event
  # (type, createdAt, data). Pass the raw body exactly as received. Delivery is at
  # least once, so deduplicate on the Post-Yaps-Delivery header.
  def self.verify_webhook(raw_body, headers, secret, tolerance: 300, now: Time.now.to_i)
    lower = headers.to_h.transform_keys { |key| key.to_s.downcase }
    fetch = ->(name) { Array(lower[name]).first.to_s }
    timestamp = fetch.call("post-yaps-timestamp")
    raise WebhookVerificationError, "Missing or invalid Post-Yaps-Timestamp header." unless timestamp.match?(/\A\d+\z/)
    raise WebhookVerificationError, "The webhook timestamp is outside the allowed tolerance." if (now - timestamp.to_i).abs > tolerance

    expected = "v1=#{OpenSSL::HMAC.hexdigest("SHA256", secret, "#{timestamp}.#{raw_body}")}"
    signature = fetch.call("post-yaps-signature")
    unless signature.bytesize == expected.bytesize && OpenSSL.fixed_length_secure_compare(signature, expected)
      raise WebhookVerificationError, "The webhook signature does not match."
    end

    JSON.parse(raw_body)
  end
end
