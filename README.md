# ADSBiq MCP Server

Official bounded, read-only Model Context Protocol access to live ADSBiq aircraft data.

- Remote Streamable HTTP: `https://adsbiq.com/mcp`
- Local stdio bridge: `python adsbiq_mcp.py`
- Authentication: set `ADSBIQ_API_KEY` in the client process environment.
- Tools: `get_aircraft` (one hex), `nearby_aircraft` (maximum 50 aircraft/250 nm), and `network_stats` (four aggregates).
- No feeder identity, receiver details, RF metrics, credentials, write operations, prompts, or resources are exposed.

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

Version 0.1.0. MIT licensed.
