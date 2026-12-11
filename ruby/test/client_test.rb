# frozen_string_literal: true

require "minitest/autorun"
require_relative "../lib/post_yaps"

class ClientTest < Minitest::Test
  def client(responses, seen)
    transport = lambda do |method, url, headers, body|
      seen << { method: method, url: url, headers: headers, body: body }
      responses.shift
    end
    PostYaps::Client.new(api_key: "mill_test", base_url: "https://api.invalid/v1", max_retry_delay: 0.05, transport: transport)
  end

  def test_keyed_write_reuses_its_key_when_retrying_a_rate_limit
    seen = []
    c = client([PostYaps::Response.new(429, { "retry-after" => "0" }, '{"error":"slow down"}'),
                PostYaps::Response.new(201, {}, '{"post":{"id":"p1","revision":1},"issues":[]}')], seen)
    draft = c.posts.quick({ caption: "hi", channelIds: ["c1"] })
    assert_equal "p1", draft["post"]["id"]
    assert_equal 2, seen.size
    assert_equal seen[0][:headers]["Idempotency-Key"], seen[1][:headers]["Idempotency-Key"]
    assert_equal "https://api.invalid/v1/posts/quick", seen[0][:url]
    assert_equal "Bearer mill_test", seen[0][:headers]["Authorization"]
    assert_equal '{"caption":"hi","channelIds":["c1"]}', seen[0][:body]
  end

  def test_unkeyed_write_is_not_retried_and_errors_carry_details
    seen = []
    c = client([PostYaps::Response.new(503, {}, '{"error":"try later","issues":[{"code":"x"}]}')], seen)
    error = assert_raises(PostYaps::Error) { c.captions.assist({ prompt: "hi" }) }
    assert_equal [503, "try later", 1], [error.status, error.message, error.issues.size]
    assert_equal 1, seen.size
  end

  def test_path_and_query_encoding
    seen = []
    c = client([PostYaps::Response.new(200, {}, "{}"), PostYaps::Response.new(200, {}, "{}")], seen)
    c.setup.connect_link(query: { platforms: %w[tiktok x] })
    c.posts.get("a/b")
    assert_equal "https://api.invalid/v1/setup/connect?platforms=tiktok%2Cx", seen[0][:url]
    assert_equal "https://api.invalid/v1/posts/a%2Fb", seen[1][:url]
  end

  def test_verify_webhook
    body = '{"type":"webhook.test","createdAt":"2026-12-11T00:00:00Z","data":{"message":"hello"}}'
    headers = { "Post-Yaps-Timestamp" => "1765411200", "Post-Yaps-Signature" => "v1=a804b8c725d5918c2e00a97db149de56db6c72cb407d4e383c5bf14b638f5d88" }
    assert_equal "hello", PostYaps.verify_webhook(body, headers, "whsec_test_secret", now: 1_765_411_210)["data"]["message"]
    assert_raises(PostYaps::WebhookVerificationError) { PostYaps.verify_webhook("#{body} ", headers, "whsec_test_secret", now: 1_765_411_210) }
    assert_raises(PostYaps::WebhookVerificationError) { PostYaps.verify_webhook(body, headers, "whsec_test_secret", now: 1_765_411_200 + 3600) }
  end
end
