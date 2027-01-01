"""Validate every imported agent folder under agents/."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "agents"
CREDITS_FILE = ROOT / "CREDITS.md"


def _agent_dirs() -> list[Path]:
    if not AGENTS_DIR.exists():
        return []
    return sorted(p for p in AGENTS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))


def test_repo_basics() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "LICENSE").is_file()
    assert CREDITS_FILE.is_file()


@pytest.mark.parametrize("agent_dir", _agent_dirs(), ids=lambda p: p.name)
def test_agent_required_files_and_credit(agent_dir: Path) -> None:
    required = [
        "ORIGINAL.md",
        "LICENSE",
        "server.py",
        "WRAPPER_SPEC.md",
        "eval_rubric.yaml",
        "SCORECARD.json",
        "SCORECARD.md",
        "manifest.json",
    ]
    for name in required:
        assert (agent_dir / name).is_file(), f"Missing {name} in {agent_dir.name}"

    original_md = (agent_dir / "ORIGINAL.md").read_text(encoding="utf-8")
    for field in ("Repository", "Author", "License", "Commit"):
        assert field in original_md, f"ORIGINAL.md missing {field} in {agent_dir.name}"

    scorecard = json.loads((agent_dir / "SCORECARD.json").read_text(encoding="utf-8"))
    after = scorecard["after"]
    assert after["alone_min"] >= 80.0, f"{agent_dir.name} alone_min < 80"
    assert after["chain_min"] >= 80.0, f"{agent_dir.name} chain_min < 80"

    credits_text = CREDITS_FILE.read_text(encoding="utf-8")
    assert agent_dir.name in credits_text, f"{agent_dir.name} missing from CREDITS.md"


@pytest.mark.parametrize("agent_dir", _agent_dirs(), ids=lambda p: p.name)
def test_agent_mcp_stdio_smoke(agent_dir: Path) -> None:
    server = agent_dir / "server.py"
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "ci", "version": "1.0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
    ]
    stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
    proc = subprocess.run(
        [sys.executable, str(server)],
        input=stdin_payload,
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    assert proc.returncode == 0, f"server exited {proc.returncode}: {proc.stderr}"
    lines = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
    by_id = {m["id"]: m for m in lines if "id" in m}
    assert 1 in by_id and "result" in by_id[1]
    assert 2 in by_id and "result" in by_id[2]
    tools = by_id[2]["result"]["tools"]
    assert len(tools) >= 1

    # Smoke call first tool
    first_tool = tools[0]["name"]
    call_req = [
        requests[0],
        requests[1],
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": first_tool, "arguments": {"query": "smoke test"}}},
    ]
    proc2 = subprocess.run(
        [sys.executable, str(server)],
        input="\n".join(json.dumps(r) for r in call_req) + "\n",
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    assert proc2.returncode == 0, proc2.stderr
    lines2 = [json.loads(line) for line in proc2.stdout.splitlines() if line.strip()]
    by_id2 = {m["id"]: m for m in lines2 if "id" in m}
    assert 3 in by_id2 and "result" in by_id2[3]
    assert not by_id2[3]["result"].get("isError", False)
