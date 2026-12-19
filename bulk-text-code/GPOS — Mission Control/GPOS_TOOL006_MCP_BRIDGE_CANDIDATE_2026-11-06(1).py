"""GPOS TOOL006 MCP bridge candidate.

Expose only on loopback. Requires an approved Secure MCP Tunnel or an
authenticated HTTPS gateway; never expose this unauthenticated server publicly.
No installation, signing, deployments, secrets or arbitrary command execution.
"""
import os
import subprocess
import sys
from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("GPOS Mission Control")

def frontdoor() -> Path:
    configured = os.environ.get("GPOS_TOOL006_FRONTDOOR", "")
    if not configured:
        raise RuntimeError("HOLD: existing TOOL006 front-door path is not configured")
    path = Path(configured).resolve(strict=True)
    if not path.is_file() or path.name != "gpos_tool006_frontdoor_slice03.py":
        raise RuntimeError("HOLD: expected original TOOL006 front door not found")
    return path

@mcp.tool()
def gpos_status() -> dict:
    """Read-only: check whether the approved TOOL006 entrypoint is present."""
    try:
        p = frontdoor()
        return {"state": "ENTRYPOINT_FOUND", "file": p.name,
                "antfarm": "NOT_EXECUTED", "native_chat_ingress": "THIS_PLUGIN_ONLY"}
    except (OSError, RuntimeError) as error:
        return {"state": "HOLD", "reason": str(error)}

@mcp.tool()
def gpos_antfarm_froggy_check() -> dict:
    """Invoke the EXISTING bounded Froggy Ant Farm local check.
    No APK build, deployment, phone action or install.
    """
    try:
        p = frontdoor()
        cp = subprocess.run(
            [sys.executable, str(p), "--antfarm-realcrew-froggy"],
            cwd=str(p.parent), text=True, capture_output=True,
            timeout=90, check=False, env={**os.environ, "PYTHONUNBUFFERED": "1"}
        )
        return {
            "state": "EXECUTED" if cp.returncode == 0 else "HOLD",
            "exit_code": cp.returncode,
            "stdout_tail": cp.stdout[-5000:],
            "stderr_tail": cp.stderr[-2000:],
            "scope": "DETERMINISTIC_LOCAL_WORKERS_ONLY"
        }
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        return {"state": "HOLD", "reason": str(error)}

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1",
            port=8000, stateless_http=True, json_response=True)
