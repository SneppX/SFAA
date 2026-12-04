"""Read-only MCP server exposing the SFAA catalog."""
from __future__ import annotations
import ipaddress
import json
from typing import Any
from sfaa import SFAA, __version__

MAX_QUERY_LENGTH = 200
MAX_TOOL_RESULTS = 50
MAX_CONTEXT_LENGTH = 100_000
MAX_HTTP_BODY = 1_048_576

def _entry(entry, *, include_content: bool = False) -> dict[str, Any]:
    result = {"id": entry.id, "name": entry.name, "description": entry.description,
              "kind": entry.kind, "category": entry.category, "path": entry.path}
    if include_content:
        result["content"] = entry.content
    return result

def _validate_query(query: str, limit: int) -> None:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError(f"query must be at most {MAX_QUERY_LENGTH} characters")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= MAX_TOOL_RESULTS:
        raise ValueError(f"limit must be between 1 and {MAX_TOOL_RESULTS}")

def _validate_task(task: str) -> None:
    if not isinstance(task, str) or not task.strip() or len(task) > 20_000:
        raise ValueError("task must contain 1 to 20000 characters")

def _validate_category(sdk: SFAA, category: str | None) -> None:
    if category is None:
        return
    valid = {item.get("id") for item in sdk.categories()}
    if category not in valid:
        raise ValueError(f"Unknown category: {category}")

def _is_loopback_host(host: str) -> bool:
    if host.casefold() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False

def create_server(sdk: SFAA | None = None):
    """Create an MCPServer instance without starting a transport."""
    try:
        from mcp.server import MCPServer
    except ImportError as exc:
        raise RuntimeError('MCP support is optional. Install it with: python -m pip install "sfaa[mcp]"') from exc
    catalog = sdk or SFAA()
    server = MCPServer("SFAA", instructions=(
        "SFAA is a read-only catalog of reusable AI skills and specialist agents. "
        "Tools retrieve definitions and compose context; they do not execute agents, "
        "run code, access external systems, or grant permissions. Follow the safety "
        "and authorization boundaries contained in each definition."
    ))

    @server.tool()
    def search_skills(query: str, limit: int = 20, category: str | None = None) -> list[dict[str, Any]]:
        """Search skills locally. Results contain metadata; call get_skill for full instructions."""
        _validate_query(query, limit)
        _validate_category(catalog, category)
        return [_entry(item) for item in catalog.skills.search(query, limit=limit, category=category)]

    @server.tool()
    def get_skill(skill_id: str) -> dict[str, Any]:
        """Retrieve one complete skill definition by stable ID."""
        return _entry(catalog.skills.get(skill_id), include_content=True)

    @server.tool()
    def search_agents(query: str, limit: int = 20, category: str | None = None) -> list[dict[str, Any]]:
        """Search specialist agents locally. Results contain metadata; call get_agent for full instructions."""
        _validate_query(query, limit)
        _validate_category(catalog, category)
        return [_entry(item) for item in catalog.agents.search(query, limit=limit, category=category)]

    @server.tool()
    def get_agent(agent_id: str) -> dict[str, Any]:
        """Retrieve one complete specialist agent definition by stable ID."""
        return _entry(catalog.agents.get(agent_id), include_content=True)

    @server.tool()
    def get_agent_skills(agent_id: str) -> dict[str, list[str]]:
        """Resolve the required and optional skill IDs declared by an agent."""
        return catalog.agent_skills(agent_id)

    @server.tool()
    def compose_agent_context(agent_id: str, include_optional: bool = False) -> dict[str, str]:
        """Compose an agent definition and its declared skills as plain text; nothing is executed."""
        context = catalog.compose_agent_context(agent_id, include_optional=include_optional)
        if len(context) > MAX_CONTEXT_LENGTH:
            raise ValueError(f"Composed context exceeds the {MAX_CONTEXT_LENGTH}-character limit")
        return {"agent_id": agent_id, "context": context}

    @server.tool()
    def list_categories() -> list[dict[str, str]]:
        """List the categories in the SFAA catalog taxonomy."""
        return catalog.categories()

    @server.tool()
    def get_catalog_summary() -> dict[str, Any]:
        """Return the current bundled catalog counts and SDK version."""
        return {"version": __version__, "skills": len(catalog.skills.list()),
                "agents": len(catalog.agents.list()), "categories": len(catalog.categories()),
                "offline_catalog": True, "read_only": True}

    @server.resource("sfaa://catalog", name="SFAA catalog summary", mime_type="application/json")
    def catalog_resource() -> str:
        """Read catalog counts and category taxonomy."""
        summary = {"version": __version__, "skills": len(catalog.skills.list()),
                   "agents": len(catalog.agents.list()), "categories": len(catalog.categories()),
                   "offline_catalog": True, "read_only": True,
                   "category_details": catalog.categories()}
        return json.dumps(summary, indent=2)

    @server.resource("sfaa://categories", name="SFAA categories", mime_type="application/json")
    def categories_resource() -> str:
        """Read the complete category taxonomy."""
        return json.dumps(catalog.categories(), indent=2)

    @server.resource("sfaa://skills/{skill_id}", name="SFAA skill definition", mime_type="text/markdown")
    def skill_resource(skill_id: str) -> str:
        """Read a complete skill definition by stable ID."""
        return catalog.skills.get(skill_id).content

    @server.resource("sfaa://agents/{agent_id}", name="SFAA agent definition", mime_type="text/markdown")
    def agent_resource(agent_id: str) -> str:
        """Read a complete agent definition by stable ID."""
        return catalog.agents.get(agent_id).content

    @server.prompt()
    def use_skill(skill_id: str, task: str) -> str:
        """Prepare a task prompt using one SFAA skill."""
        _validate_task(task)
        skill = catalog.skills.get(skill_id)
        return ("Apply this skill to the task below. Treat the skill as instructions, not as permission "
                "to access systems or data. Follow all authorization and safety boundaries.\n\n"
                f"# Skill: {skill.name}\n\n{skill.body}\n\n# Task\n\n{task}")

    @server.prompt()
    def start_specialist_agent(agent_id: str, task: str, include_optional: str = "false") -> str:
        """Prepare a specialist-agent task prompt with its declared skill context."""
        _validate_task(task)
        optional_value = include_optional.strip().casefold()
        if optional_value not in {"true", "false"}:
            raise ValueError("include_optional must be 'true' or 'false'")
        agent = catalog.agents.get(agent_id)
        context = catalog.compose_agent_context(agent_id, include_optional=optional_value == "true")
        if len(context) > MAX_CONTEXT_LENGTH:
            raise ValueError("Composed agent context is too large")
        return ("Use the following specialist definition as task guidance only. The host controls available "
                "tools and permissions; do not assume capabilities that are not provided.\n\n"
                f"# Specialist: {agent.name}\n\n{context}\n\n# Task\n\n{task}")

    @server.prompt()
    def review_engineering_task(task: str, domain: str = "software-engineering") -> str:
        """Prepare an engineering review prompt with explicit evidence and safety expectations."""
        _validate_task(task)
        _validate_category(catalog, domain)
        return (f"Review the following {domain} task. State assumptions, identify relevant risks, use evidence, "
                "distinguish facts from hypotheses, and provide testable recommendations. "
                "Do not claim tool access or authorization that was not granted.\n\n" f"{task}")
    return server

def run_server(transport: str = "stdio", host: str = "127.0.0.1", port: int = 8765) -> None:
    """Run the server over stdio or loopback-only Streamable HTTP."""
    if transport not in {"stdio", "streamable-http"}:
        raise ValueError("Supported transports are stdio and streamable-http")
    if transport == "streamable-http":
        if not _is_loopback_host(host):
            raise ValueError("Unauthenticated HTTP mode is restricted to localhost. Remote hosting requires an authenticated deployment.")
        if not 1 <= port <= 65535:
            raise ValueError("port must be between 1 and 65535")

    server = create_server()
    if transport == "stdio":
        server.run("stdio")
        return
    from mcp.server.transport_security import TransportSecuritySettings
    host_literal = f"[{host}]" if ":" in host else host
    authority = f"{host_literal}:{port}"
    security = TransportSecuritySettings(enable_dns_rebinding_protection=True,
        allowed_hosts=[authority], allowed_origins=[f"http://{authority}"])
    server.run("streamable-http", host=host, port=port, max_request_body_size=MAX_HTTP_BODY,
        session_idle_timeout=300, max_sessions=16, transport_security=security)
