# Installing Post Yaps in an MCP client

Post Yaps is a hosted MCP server. There is nothing to download, build or run.

- URL: `https://post.yaps.ai/mcp`
- Transport: Streamable HTTP
- Sign-in: OAuth 2.1 with PKCE and dynamic client registration. The client opens a browser, the person
  signs in to Post Yaps, picks a workspace and a permission level, and the client receives a token.
  No API key is needed for this route.
- Alternative: an automation key created in the Post Yaps app, sent as
  `Authorization: Bearer <key>`. Never write the key into a file in a repository.

Add this to the client's MCP configuration:

```json
{
  "mcpServers": {
    "post-yaps": {
      "type": "http",
      "url": "https://post.yaps.ai/mcp"
    }
  }
}
```

Then call `get_workspace` to confirm the connection. A Post Yaps account is required, and drafting and
publishing need a trial or a paid plan: https://post.yaps.ai/pricing/
