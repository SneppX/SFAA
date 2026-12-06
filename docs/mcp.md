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

Unauthenticated HTTP mode binds only to loopback addresses. Requests receive DNS-rebinding protection, an exact Host and Origin allowlist, and a bounded request body. Remote HTTP hosting is deliberately rejected until an authenticated deployment mode is implemented.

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

### VS Code and GitHub Copilot native configuration

For the current Copilot harness, use the native `mcpServers` format in a workspace-root `.mcp.json` or the Copilot user configuration (`~/.copilot/mcp-config.json`):

~~~json
{
  "mcpServers": {
    "sfaa": {
      "type": "stdio",
      "command": "sfaa",
      "args": ["mcp", "serve", "--transport", "stdio"]
    }
  }
}
~~~

Do not confuse this with the deprecated editor-managed `servers` format.

### Cline configuration

Add this entry to Cline's `cline_mcp_settings.json` under `mcpServers`:

~~~json
{
  "mcpServers": {
    "sfaa": {
      "command": "sfaa",
      "args": ["mcp", "serve", "--transport", "stdio"],
      "disabled": false,
      "autoApprove": []
    }
  }
}
~~~

Cline's CLI can also register the local server:

~~~bash
cline mcp add sfaa --yes -- sfaa mcp serve --transport stdio
~~~

### OpenCode configuration

Add the server under `mcp.servers` in `opencode.json` or `opencode.jsonc`:

~~~json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "sfaa": {
        "type": "local",
        "command": ["sfaa", "mcp", "serve", "--transport", "stdio"]
      }
    }
  }
}
~~~

Or register it with the OpenCode CLI:

~~~bash
opencode mcp add sfaa -- sfaa mcp serve --transport stdio
~~~

## Security model

- Read-only tools and resources.
- No shell, Python, subprocess, network-scanning, or file-writing tools.
- Stable identifiers are validated before lookup.
- Search input and result limits are bounded.
- Composed context has a maximum size.
- STDIO is the recommended local integration.
- HTTP is loopback-only and uses the SDK's DNS-rebinding protection.
- Invalid Host headers are rejected with HTTP 421.
- Invalid Origin headers are rejected with HTTP 403.
- Request bodies above the configured 1 MiB limit are rejected with HTTP 413.
- Never expose the unauthenticated HTTP listener to a LAN or public network.

## Compatibility and test evidence

The server is tested through both the official SDK's in-memory client and a real loopback HTTP server started as a subprocess. The integration test connects over Streamable HTTP and calls a read-only catalog tool. It also verifies rejection of invalid Host and Origin headers and oversized request bodies.

The Quality workflow runs these MCP tests on Python 3.12 and 3.13 and on Windows. Python 3.10 tests the core package; the optional MCP SDK v2 dependency is not installed there because it requires Python 3.11 or newer.

This verifies SFAA's protocol implementation and local HTTP transport. It does not certify native import or behavior in every AI host, nor does it claim every host supports all MCP capabilities.

## Host configuration references

The examples above are configuration templates, not proof of runtime interoperability. Host settings and MCP feature support change independently. Check the host's official documentation before copying a configuration:

- [VS Code MCP server setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- [VS Code and Copilot MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- [Cline MCP documentation](https://github.com/cline/cline/blob/main/docs/mcp/mcp-overview.mdx)
- [OpenCode MCP server documentation](https://opencode.ai/docs/mcp-servers/)

After adding the server, verify that the host lists SFAA's tools and perform a low-impact read-only tool call. A successful process launch alone is not evidence that tools, resources, or prompts are all supported by that client.
