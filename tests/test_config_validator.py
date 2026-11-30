import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from src.config_validator import validate

def test_valid():
    p, s = validate({"mcpServers": {"demo": {"command": "node", "args": ["server.js"]}}})
    assert not p and s == ["demo"]

def test_secret_rejected():
    p, _ = validate({"mcpServers": {"x": {"command": "node", "apiKey": "abc"}}})
    assert any("secret" in x for x in p)

def test_missing_command():
    p, _ = validate({"mcpServers": {"x": {}}})
    assert any("missing command" in x for x in p)

if __name__ == "__main__":
    test_valid(); test_secret_rejected(); test_missing_command(); print("OK")
