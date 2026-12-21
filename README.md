# MCP Weather

A small [Model Context Protocol](https://modelcontextprotocol.io) server that lets AI assistants look up current weather for any city. Uses the [Open-Meteo](https://open-meteo.com) API, so no API key is needed.

## Tool

| Name | Input | Returns |
|---|---|---|
| `get_weather` | `city` (string) | Condition, temperature, apparent temperature, humidity and wind speed (text in Turkish) |

## Run

```bash
pip install -r requirements.txt
python weather_server.py
```

The server communicates over stdio. Example MCP client configuration:

```json
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["/path/to/weather_server.py"]
    }
  }
}
```

## Tech

Python, MCP Python SDK (FastMCP), httpx
