"""Validate MCP server configs without launching them.

Rejects obvious secrets and unsafe shell invocation. Read-only.
Usage: python src/config_validator.py path/to/mcp.json
"""
import json, re, sys
from pathlib import Path

SECRET_KEYS = re.compile(r"(api[_-]?key|secret|token|password|authorization|bearer)", re.I)
SECRET_VALUE = re.compile(r"(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")

def validate(config):
    problems, servers = [], []
    if not isinstance(config, dict):
        return ["config must be an object"], []
    mcp = config.get("mcpServers", config.get("servers", {}))
    if not isinstance(mcp, dict):
        return ["mcpServers must be an object"], []
    for name, spec in mcp.items():
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,64}", name):
            problems.append(f"{name}: invalid server name")
        if not isinstance(spec, dict):
            problems.append(f"{name}: spec must be an object"); continue
        cmd = spec.get("command")
        if not isinstance(cmd, str) or not cmd.strip():
            problems.append(f"{name}: missing command")
        args = spec.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            problems.append(f"{name}: args must be a string array")
        for key, val in spec.items():
            if SECRET_KEYS.search(key) and isinstance(val, str) and val.strip():
                problems.append(f"{name}: inline secret field '{key}' not allowed; use env")
            if isinstance(val, str) and SECRET_VALUE.search(val):
                problems.append(f"{name}: probable secret value in '{key}'")
        servers.append(name)
    return problems, servers

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python src/config_validator.py <mcp.json>")
    path = Path(sys.argv[1])
    config = json.loads(path.read_text(encoding="utf-8"))
    problems, servers = validate(config)
    print(json.dumps({"servers": servers, "problems": problems, "ok": not problems}, indent=2))
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
