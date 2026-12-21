"""List tools from a local MCP server over stdio, without calling a tool."""

import json
from subprocess import Popen, PIPE


def send(stdin, message):
    stdin.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
    stdin.flush()


def read_result(stdout, request_id):
    for line in stdout:
        message = json.loads(line)
        if message.get("id") == request_id:
            if "error" in message:
                raise RuntimeError(message["error"]["message"])
            return message["result"]
    raise RuntimeError(f"Server closed stdout before replying to request {request_id}")


def main():
    command = ["uvx", "mcp-serp==2026.12.15.0"]
    with Popen(command, stdin=PIPE, stdout=PIPE, text=True, encoding="utf-8") as server:
        try:
            send(server.stdin, {
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26",
                    "capabilities": {},
                    "clientInfo": {"name": "hello-agents", "version": "1"},
                },
            })
            read_result(server.stdout, 1)
            send(server.stdin, {"method": "notifications/initialized"})
            send(server.stdin, {"id": 2, "method": "tools/list"})
            for tool in read_result(server.stdout, 2)["tools"]:
                print(tool["name"])
        finally:
            server.terminate()


if __name__ == "__main__":
    main()
