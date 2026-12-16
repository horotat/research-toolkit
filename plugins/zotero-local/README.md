# Zotero Local

Optional desktop companion for Academic Research Toolkit. Skip it if your assistant already has Zotero access.

1. Install [Zotero](https://www.zotero.org/) and open Settings → Advanced. Allow other applications on this computer to communicate with Zotero. Leave Zotero running.
2. Install [Zotero MCP](https://github.com/54yyyu/zotero-mcp) with `uv tool install zotero-mcp-server==0.4.1` and check that `zotero-mcp version` works from your assistant's PATH.
3. Load this plugin in a local client that supports stdio. Restart the client. Ask it to look up one known title in your library and return only its year and DOI.

The plugin starts `zotero-mcp serve` with ZOTERO_LOCAL=true. No API key is bundled. This is a third-party connector. Its capabilities depend on your local configuration, including any existing write credentials. Review available tools and keep write permissions disabled unless you need them. Tool results may be shared with your AI provider. Never expose the local port to the internet. This companion does not run in a web-only chat.

Claude Code installation from the public marketplace

```text
/plugin install zotero-local --marketplace horotat/research-toolkit
```
