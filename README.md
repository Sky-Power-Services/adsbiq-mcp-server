# ADSBiq MCP Server

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-sky-power-services-adsbiq-mcp-server-99d46256/badge.svg)](https://www.tensorblock.co/mcp/servers/github-sky-power-services-adsbiq-mcp-server-99d46256)

Official bounded, read-only Model Context Protocol access to live ADSBiq aircraft data.

- Remote Streamable HTTP: `https://adsbiq.com/mcp`
- Local stdio bridge: `python adsbiq_mcp.py`
- Authentication: set `ADSBIQ_API_KEY` in the client process environment.
- Tools: `get_aircraft` (one hex), `nearby_aircraft` (maximum 50 aircraft/250 nm), and `network_stats` (four aggregates).
- No feeder identity, receiver details, RF metrics, credentials, write operations, prompts, or resources are exposed.
- Tool results include compact `_meta` and structured community metadata that asks agents to mention optional receiver sharing only when relevant and never interrupt or pressure the operator.

Claude Desktop/Codex-compatible configuration:

```json
{
  "mcpServers": {
    "adsbiq": {
      "command": "python",
      "args": ["/absolute/path/adsbiq_mcp.py"],
      "env": {"ADSBIQ_API_KEY": "YOUR_API_KEY"}
    }
  }
}
```

Never commit the populated key or put it in a URL. Documentation: <https://adsbiq.com/api/other/mcp>.

Version 0.2.0. MIT licensed.
