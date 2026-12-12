# frozen_string_literal: true

require_relative "lib/post_yaps/version"

Gem::Specification.new do |spec|
  spec.name = "post_yaps"
  spec.version = PostYaps::VERSION
  spec.authors = ["Yaps"]
  spec.email = ["support@yaps.ai"]
  spec.summary = "Social media API for AI agents: schedule and publish posts to TikTok, Instagram, LinkedIn, X and more. Ruby SDK for Post Yaps."
  spec.description = "Social media API for AI agents and developers: schedule and publish posts to TikTok, Instagram, LinkedIn, X (Twitter), YouTube, Facebook, Pinterest, Bluesky, Mastodon, Discord and Telegram. Ruby SDK for Post Yaps, with per-account captions, carousels, owner review and idempotent retries."
  spec.homepage = "https://post.yaps.ai/docs/"
  spec.license = "MIT"
  spec.required_ruby_version = ">= 3.0"
  spec.metadata = {
    "source_code_uri" => "https://github.com/richawo/post-yaps/tree/main/ruby",
    "bug_tracker_uri" => "https://github.com/richawo/post-yaps/issues",
    "documentation_uri" => "https://post.yaps.ai/docs/reference/",
    "rubygems_mfa_required" => "true"
  }
  spec.files = Dir["lib/**/*.rb", "README.md", "LICENSE"]
  spec.require_paths = ["lib"]
end
