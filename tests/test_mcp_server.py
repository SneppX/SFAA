from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

pytest.importorskip("mcp")

from mcp import Client

from sfaa import SFAA
from sfaa.mcp.server import _is_loopback_host, create_server, run_server


ROOT = Path(__file__).resolve().parents[1]


def _render(result) -> str:
    parts = []
    for field in ("content", "contents", "messages"):
        for item in getattr(result, field, []) or []:
            text = getattr(item, "text", None)
            if text:
                parts.append(text)
            content = getattr(item, "content", None)
            nested_text = getattr(content, "text", None)
            if nested_text:
                parts.append(nested_text)
            elif isinstance(content, str):
                parts.append(content)
    structured = getattr(result, "structured_content", None)
    if structured is not None:
        parts.append(str(structured))
    return "\n".join(parts) + "\n" + str(result)


def test_server_exposes_tools_resources_and_prompts():
    server = create_server(SFAA(ROOT))

    async def exercise():
        async with Client(server, raise_exceptions=True) as client:
            tools = await client.list_tools()
            names = {tool.name for tool in tools.tools}
            assert names == {
                "search_skills", "get_skill", "search_agents", "get_agent",
                "get_agent_skills", "compose_agent_context", "list_categories",
                "get_catalog_summary",
            }

            search = await client.call_tool("search_skills", {"query": "binary", "limit": 10, "category": "reverse-engineering"})
            assert not search.is_error
            assert "binary-static-analysis" in _render(search)

            skill = await client.call_tool("get_skill", {"skill_id": "binary-static-analysis"})
            assert not skill.is_error
            assert "Binary Static Analysis" in _render(skill)

            agent = await client.call_tool("get_agent", {"agent_id": "reverse-engineering-specialist"})
            assert not agent.is_error
            assert "Reverse Engineering Specialist" in _render(agent)

            dependencies = await client.call_tool(
                "get_agent_skills", {"agent_id": "reverse-engineering-specialist"}
            )
            assert not dependencies.is_error
            assert "binary-static-analysis" in _render(dependencies)

            context = await client.call_tool(
                "compose_agent_context", {"agent_id": "reverse-engineering-specialist"}
            )
            assert not context.is_error
            assert "Binary Static Analysis" in _render(context)

            summary = await client.call_tool("get_catalog_summary", {})
            assert not summary.is_error
            summary_text = _render(summary)
            assert '"skills": 220' in summary_text or "'skills': 220" in summary_text
            assert '"agents": 220' in summary_text or "'agents': 220" in summary_text

            categories = await client.call_tool("list_categories", {})
            assert not categories.is_error
            assert "reverse-engineering" in _render(categories)

            catalog_resource = await client.read_resource("sfaa://catalog")
            assert '"skills": 220' in _render(catalog_resource) or "'skills': 220" in _render(catalog_resource)

            skill_resource = await client.read_resource("sfaa://skills/binary-static-analysis")
            assert "Binary Static Analysis" in _render(skill_resource)

            prompts = await client.list_prompts()
            prompt_names = {prompt.name for prompt in prompts.prompts}
            assert {"use_skill", "start_specialist_agent", "review_engineering_task"} <= prompt_names

            prompt = await client.get_prompt(
                "use_skill", {"skill_id": "binary-static-analysis", "task": "Inspect an owned binary."}
            )
            assert "Inspect an owned binary." in _render(prompt)

            specialist_prompt = await client.get_prompt(
                "start_specialist_agent",
                {"agent_id": "reverse-engineering-specialist", "task": "Analyze a supplied executable."},
            )
            assert "Analyze a supplied executable." in _render(specialist_prompt)

            review_prompt = await client.get_prompt(
                "review_engineering_task",
                {"task": "Review this API design.", "domain": "software-engineering"},
            )
            assert "Review this API design." in _render(review_prompt)

    asyncio.run(exercise())


def test_mcp_tools_reject_oversized_search_and_path_traversal():
    server = create_server(SFAA(ROOT))

    async def exercise():
        async with Client(server, raise_exceptions=True) as client:
            oversized = await client.call_tool("search_skills", {"query": "x" * 201})
            assert oversized.is_error
            traversal = await client.call_tool("get_skill", {"skill_id": "../outside"})
            assert traversal.is_error
            bad_limit = await client.call_tool("search_agents", {"query": "security", "limit": 500})
            assert bad_limit.is_error

    asyncio.run(exercise())


def test_http_listener_only_accepts_loopback_hosts():
    assert _is_loopback_host("127.0.0.1")
    assert _is_loopback_host("localhost")
    assert _is_loopback_host("::1")
    assert not _is_loopback_host("0.0.0.0")
    assert not _is_loopback_host("192.0.2.1")



def test_http_server_refuses_non_loopback_bind(monkeypatch):
    monkeypatch.setattr("sfaa.mcp.server.create_server", lambda: object())
    with pytest.raises(ValueError, match="localhost"):
        run_server(transport="streamable-http", host="0.0.0.0", port=8765)


def test_http_security_validation_runs_before_optional_server_import(monkeypatch):
    def fail_if_created():
        raise RuntimeError("MCP server should not be initialized for an invalid bind")

    monkeypatch.setattr("sfaa.mcp.server.create_server", fail_if_created)
    with pytest.raises(ValueError, match="localhost"):
        run_server(transport="streamable-http", host="0.0.0.0", port=8765)



def test_streamable_http_server_works_over_a_real_loopback_socket():
    import os
    import socket
    import subprocess
    import sys
    import time

    with socket.socket() as reservation:
        reservation.bind(("127.0.0.1", 0))
        port = reservation.getsockname()[1]

    code = (
        "from sfaa.mcp.server import run_server; "
        "run_server(transport='streamable-http', host='127.0.0.1', "
        "port=int(__import__('sys').argv[1]))"
    )
    env = os.environ.copy()
    existing_pythonpath = env.get("PYTHONPATH")
    env["PYTHONPATH"] = str(ROOT) + (
        os.pathsep + existing_pythonpath if existing_pythonpath else ""
    )
    process = subprocess.Popen(
        [sys.executable, "-c", code, str(port)],
        cwd=ROOT,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise AssertionError(
                    f"SFAA MCP HTTP server exited during startup: {process.returncode}"
                )
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                    break
            except OSError:
                time.sleep(0.05)
        else:
            raise AssertionError("SFAA MCP HTTP server did not start within 15 seconds")

        import urllib.error
        import urllib.request

        endpoint = f"http://127.0.0.1:{port}/mcp"

        def expect_http_error(request, expected_status):
            try:
                with urllib.request.urlopen(request, timeout=3) as response:
                    raise AssertionError(
                        f"Expected HTTP {expected_status}, received {response.status}"
                    )
            except urllib.error.HTTPError as error:
                assert error.code == expected_status

        invalid_host = urllib.request.Request(
            endpoint, method="GET", headers={"Host": "attacker.example"}
        )
        expect_http_error(invalid_host, 421)

        invalid_origin = urllib.request.Request(
            endpoint, method="GET", headers={"Origin": "https://attacker.example"}
        )
        expect_http_error(invalid_origin, 403)

        oversized_body = urllib.request.Request(
            endpoint,
            data=b"{" * (1_048_576 + 1),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        expect_http_error(oversized_body, 413)

        async def exercise():
            async with Client(f"http://127.0.0.1:{port}/mcp") as client:
                result = await client.call_tool("get_catalog_summary", {})
                assert not result.is_error
                rendered = _render(result)
                assert "220" in rendered
                assert "read_only" in rendered

        asyncio.run(exercise())
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
