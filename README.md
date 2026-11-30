# BAI MCP Integrations

Documentation, templates and safe validation tooling for Model Context Protocol (MCP) integrations used in BAI Digital Hub video, content and social workflows.

## Scope
- Config validation (no server launch)
- Example server templates
- Integration notes for Lumen, CapCut and OpenChatCut
- Security guidance: no inline secrets, no shell strings

## Install
```bash
git clone https://github.com/ybaleshwar353-ops/BAI-MCP-Integrations.git
cd BAI-MCP-Integrations
python -m venv .venv && .venv\Scripts\activate
```

## Usage
```bash
python src/config_validator.py templates/mcp-server.example.json
```

## Status
Alpha. Validator implemented and tested locally. Integration notes are documentation only; live servers are not shipped.

## License
MIT for original code. Third-party tools retain their licenses.
