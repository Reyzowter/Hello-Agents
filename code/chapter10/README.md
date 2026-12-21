# Chapter 10 Code Examples

> MCP, A2A, ANP protocol deep-dives

Runnable code examples for Chapter 10.

## Setup

```bash
pip install -r ../requirements.txt
```

## Files

- [`mcp_demo.py`](mcp_demo.py) shows the in-process MCP pattern with a model.
- [`mcp_stdio_discovery.py`](mcp_stdio_discovery.py) lists tools from an actual
  MCP process without using a model.

### List tools over stdio

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) so `uvx`
is on PATH. From this directory, run the example with Python 3.9 or later:

```bash
ACEDATACLOUD_API_TOKEN=local-discovery-only python mcp_stdio_discovery.py
```

The value shown is a placeholder for the local process startup. The client
sends `initialize`, then `notifications/initialized`, then `tools/list`.
It prints the tool names, including `serp_list_search_types`, and stops.
Tool calls such as Google search have separate authentication and usage charges.

The example uses the public [SerpMCP](https://github.com/AceDataCloud/SerpMCP)
server maintained by Ace Data Cloud.
