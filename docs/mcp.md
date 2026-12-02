# SFAA Model Context Protocol Server

SFAA provides an optional read-only MCP server built with the official MCP Python SDK v2. See the [official SDK documentation](https://py.sdk.modelcontextprotocol.io/) and [SDK source](https://github.com/modelcontextprotocol/python-sdk).

## Requirements and installation

MCP SDK v2 requires Python 3.11 or newer. The core SFAA SDK remains compatible with Python 3.10.

~~~bash
python -m pip install "sfaa[mcp]"
~~~

## Start the server

The default transport is local STDIO:

~~~bash
sfaa mcp serve
~~~

The server also supports local Streamable HTTP:

~~~bash
sfaa mcp serve --transport streamable-http --host 127.0.0.1 --port 8765
~~~

Unauthenticated HTTP mode binds only to loopback addresses. Requests receive DNS-rebinding protection, an allow-listed Host and Origin, and a bounded body size. Remote HTTP hosting is deliberately rejected until an authenticated deployment mode is implemented.

## Available tools

- search_skills
- get_skill
- search_agents
- get_agent
- get_agent_skills
- compose_agent_context
- list_categories
- get_catalog_summary

Search is local and bounded. The tools retrieve catalog definitions, dependency information, and composed text. They do not execute agents, run arbitrary code, write files, access external systems, or grant permissions.

## Resources

- sfaa://catalog
- sfaa://categories
- sfaa://skills/{skill_id}
- sfaa://agents/{agent_id}

## Prompts

- use_skill
- start_specialist_agent
- review_engineering_task

Prompts prepare context for the host. The host remains responsible for execution, tool availability, authorization, and permission enforcement.

## Example host configurations

These are configuration templates. Host-specific configuration keys and MCP feature support vary by product version; verify them against the host's current documentation.

### Claude Desktop-style STDIO configuration

~~~json
{
  "mcpServers": {
    "sfaa": {
      "command": "sfaa",
      "args": ["mcp", "serve", "--transport", "stdio"]
    }
  }
}
~~~

### Cursor-style STDIO configuration

~~~json
{
  "mcpServers": {
    "sfaa": {
      "command": "sfaa",
      "args": ["mcp", "serve", "--transport", "stdio"]
    }
  }
}
~~~

### VS Code MCP configuration template

~~~json
{
  "servers": {
    "sfaa": {
      "type": "stdio",
      "command": "sfaa",
      "args": ["mcp", "serve", "--transport", "stdio"]
    }
  }
}
~~~

## Security model

- Read-only tools and resources.
- No shell, Python, subprocess, network-scanning, or file-writing tools.
- Stable identifiers are validated before lookup.
- Search input and result limits are bounded.
- Composed context has a maximum size.
- STDIO is the recommended local integration.
- HTTP is loopback-only and uses the SDK's DNS-rebinding protection.
- Never expose the unauthenticated HTTP listener to a LAN or public network.

## Compatibility status

The MCP server is tested through the official SDK's in-memory client on supported Python versions. This verifies protocol-level tools, resources, and prompts. It does not claim that every AI host has been tested, nor that every host supports all three MCP capabilities.
