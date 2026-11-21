#!/usr/bin/env python3
"""
mcp_server.py — CARLA plugin MCP bridge for Axim-Skills.

Self-contained design (works on a fresh clone with zero external setup):

  * carla_list_skills / carla_read_skill read from the VENDOR skill catalog
    shipped inside this plugin (plugins/carla/skills/...), so they always work.
  * The upstream CARLA Node agentic-tools server (Util/AgenticTools in a local
    carla-simulator/carla checkout) is used ONLY for the live tools
    (check_prerequisites/get_config/set_config) and only when such a checkout
    is actually present. When it is not, those tools degrade to a clear
    "install CARLA" message instead of hard-failing.

CARLA checkout location resolution (for the optional live tools):
  1. $CARLA_SRC env var (absolute, or $HOME-relative) if set
  2. a sibling 'carla-src' next to the axim-skills repo (this plugin's grandparent)
  3. a sibling 'carla' next to the axim-skills repo
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

PLUGIN_ROOT = Path(__file__).resolve().parent          # plugins/carla
REPO_ROOT = PLUGIN_ROOT.parent.parent.resolve()        # axim-skills

# --- Vendored skill catalog (always available) -----------------------------
VENDORED_SKILLS = PLUGIN_ROOT / "skills"

# --- Optional live CARLA checkout ------------------------------------------
def _resolve_carla_src() -> Optional[Path]:
    override = os.environ.get("CARLA_SRC", "").strip()
    if override:
        p = Path(override)
        if not p.is_absolute():
            p = Path.home() / override
        return p.resolve()
    for cand in (REPO_ROOT.parent / "carla-src", REPO_ROOT.parent / "carla"):
        if (cand / "Util" / "AgenticTools").exists():
            return cand.resolve()
    return None

CARLA_SRC = _resolve_carla_src()
AGENTIC_TOOLS = (CARLA_SRC / "Util" / "AgenticTools") if CARLA_SRC else None

# Node may live outside the inherited PATH (e.g. Homebrew on Apple Silicon).
def _find_node() -> Optional[str]:
    found = shutil.which("node")
    if found:
        return found
    for cand in ("/opt/homebrew/bin/node", "/usr/local/bin/node", "/opt/local/bin/node"):
        if Path(cand).exists():
            return cand
    return None

NODE_BIN = _find_node()
_NODE_DIR = str(Path(NODE_BIN).parent) if NODE_BIN else None
UPSTREAM_CMD = (
    [NODE_BIN, str(AGENTIC_TOOLS / "bin" / "carla-agentic-tools.js")]
    if (NODE_BIN and AGENTIC_TOOLS) else None
)
UPSTREAM_CWD = str(AGENTIC_TOOLS) if AGENTIC_TOOLS else None
UPSTREAM_ENV = {
    **os.environ,
    "PATH": (_NODE_DIR + os.pathsep + os.environ.get("PATH", "/usr/bin:/bin")) if _NODE_DIR else os.environ.get("PATH", ""),
}

# Upstream Node server tool names -> bridged (namespaced) names.
UPSTREAM_TOOLS = ["check_prerequisites", "get_config", "set_config"]


def _node_available() -> bool:
    return NODE_BIN is not None and AGENTIC_TOOLS is not None and AGENTIC_TOOLS.exists()


def _skill_summary(skill_md: Path) -> str:
    try:
        for line in skill_md.read_text(encoding="utf-8", errors="replace").splitlines()[:20]:
            if line.startswith("# "):
                return line[2:].strip()
            if line.lower().startswith("description:"):
                return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return ""


def carla_list_skills() -> Dict[str, Any]:
    if not (VENDORED_SKILLS and vendored_exists()):
        return {"ok": False, "error": f"Vendored CARLA skills dir not found at {VENDORED_SKILLS}"}
    skills = []
    for sub in sorted(VENDORED_SKILLS.iterdir()):
        if not sub.is_dir() or sub.name.startswith("."):
            continue
        for skill_md in sorted(sub.glob("*/SKILL.md")):
            skills.append({
                "name": skill_md.parent.name,
                "subsystem": sub.name,
                "summary": _skill_summary(skill_md) or skill_md.parent.name,
            })
    return {"ok": True, "count": len(skills), "skills": skills}


def vendored_exists() -> bool:
    return bool(VENDORED_SKILLS) and Path(VENDORED_SKILLS).exists()


def carla_read_skill(name: str) -> Dict[str, Any]:
    if not (VENDORED_SKILLS and vendored_exists()):
        return {"ok": False, "error": f"Vendored CARLA skills dir not found at {VENDORED_SKILLS}"}
    matches = list(VENDORED_SKILLS.glob(f"*/{name}/SKILL.md"))
    if not matches:
        low = name.lower()
        matches = [m for m in Path(VENDORED_SKILLS).glob("*/SKILL.md") if m.parent.name.lower() == low]
    if not matches:
        return {"ok": False, "error": f"CARLA skill '{name}' not found in the vendored catalog"}
    skill_md = matches[0]
    return {
        "ok": True,
        "skill": skill_md.parent.name,
        "subsystem": skill_md.parent.parent.name,
        "content": skill_md.read_text(encoding="utf-8", errors="replace"),
    }


class Upstream:
    """Lazily-spawned proxy to the CARLA Node MCP server over stdio (optional)."""

    def __init__(self) -> None:
        self._proc: Optional[subprocess.Popen] = None
        self._id = 0

    def available(self) -> bool:
        return _node_available()

    def _ensure(self) -> Optional[subprocess.Popen]:
        if not self.available():
            return None
        if self._proc is None or self._proc.poll() is not None:
            try:
                self._proc = subprocess.Popen(
                    UPSTREAM_CMD,
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    cwd=UPSTREAM_CWD,
                    env=UPSTREAM_ENV,
                )
            except Exception:
                self._proc = None
        return self._proc

    def _next_id(self) -> int:
        self._id += 1
        return self._id

    def _roundtrip(self, method: str, params: Dict[str, Any]) -> Any:
        proc = self._ensure()
        if proc is None or proc.stdin is None or proc.stdout is None:
            return {
                "ok": False,
                "error": (
                    "Live CARLA tools require a local carla-simulator/carla checkout "
                    "with Util/AgenticTools and a Node runtime. Set CARLA_SRC to your "
                    "checkout path (or clone carla next to this repo) to enable them. "
                    "The skill catalog (carla_list_skills/carla_read_skill) still works."
                ),
            }
        req_id = self._next_id()
        frame = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}
        try:
            proc.stdin.write(json.dumps(frame) + "\n")
            proc.stdin.flush()
        except Exception as e:
            return {"ok": False, "error": f"Failed to send frame to upstream: {e}"}
        try:
            for line in proc.stdout:
                line = line.strip()
                if not line:
                    continue
                try:
                    resp = json.loads(line)
                except Exception:
                    continue
                if resp.get("id") == req_id:
                    if "result" in resp:
                        return resp["result"]
                    if "error" in resp:
                        err = resp["error"]
                        return {"ok": False, "error": err.get("message", str(err))}
        except Exception as e:
            return {"ok": False, "error": f"Upstream read error: {e}"}
        return {"ok": False, "error": "No matching JSON-RPC response from upstream"}

    def call(self, tool: str, arguments: Dict[str, Any]) -> Any:
        return self._roundtrip("tools/call", {"name": tool, "arguments": arguments or {}})


UPSTREAM = Upstream()


def build_tools() -> List[Dict[str, Any]]:
    tools: List[Dict[str, Any]] = [
        {
            "name": "carla_list_skills",
            "description": "List all vetted CARLA skills across subsystems (python-api, ros2, scenic, leaderboard, scenario-runner, docs, setup, ue4/ue5/ue58). Reads the vendored catalog — works with no external setup.",
            "inputSchema": {"type": "object", "properties": {}, "required": []},
        },
        {
            "name": "carla_read_skill",
            "description": "Read the full SKILL.md for a specific CARLA skill by name from the vendored catalog.",
            "inputSchema": {
                "type": "object",
                "properties": {"skill_name": {"type": "string"}},
                "required": ["skill_name"],
            },
        },
    ]
    # Live tools are only advertised when a real CARLA checkout is present.
    if UPSTREAM.available():
        for t in UPSTREAM_TOOLS:
            tools.append({
                "name": f"carla_{t}",
                "description": f"CARLA live agentic tool: {t} (proxied to the local CARLA Node MCP server).",
                "inputSchema": {"type": "object", "properties": {}, "required": []},
            })
    return tools


def handle_call(name: str, arguments: Dict[str, Any]) -> Any:
    if name == "carla_list_skills":
        return carla_list_skills()
    if name == "carla_read_skill":
        return carla_read_skill((arguments or {}).get("skill_name", ""))
    # Live tools: proxy to upstream when available, else a clear guidance message.
    if name.startswith("carla_"):
        tool = name[len("carla_"):]
        if UPSTREAM.available():
            return UPSTREAM.call(tool, arguments or {})
        return {
            "ok": False,
            "error": (
                f"Live CARLA tool '{tool}' needs a local carla-simulator/carla checkout "
                "(Util/AgenticTools) plus a Node runtime. Set CARLA_SRC to your checkout "
                "path, or clone carla next to this repo. The skill catalog still works."
            ),
        }
    return {"ok": False, "error": f"Unknown tool: {name}"}


def _serve() -> None:
    tools = build_tools()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        method = req.get("method")
        rid = req.get("id")
        if method == "initialize":
            result = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "carla-bridge", "version": "1.0"},
            }
        elif method == "tools/list":
            result = {"tools": tools}
        elif method == "tools/call":
            params = req.get("params") or {}
            result = handle_call(params.get("name", ""), params.get("arguments") or {})
        elif method == "ping":
            result = {}
        else:
            if rid is not None:
                sys.stdout.write(json.dumps({
                    "jsonrpc": "2.0", "id": rid,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                }) + "\n")
                sys.stdout.flush()
            continue
        if rid is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": rid, "result": result}) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    _serve()
