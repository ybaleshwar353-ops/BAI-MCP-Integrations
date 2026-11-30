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

## Related BAI repositories

Part of the BAI open-source alpha ecosystem:

- [BAI-AI-Video-Editing-Studio](https://github.com/ybaleshwar353-ops/BAI-AI-Video-Editing-Studio) - video editing automation scripts and MCP notes
- [BAI-MCP-Integrations](https://github.com/ybaleshwar353-ops/BAI-MCP-Integrations) - MCP config validator and integration notes
- [BAI-AI-Content-Automation](https://github.com/ybaleshwar353-ops/BAI-AI-Content-Automation) - agent pack, design engine and scoring
- [BAI-Social-Media-Automation](https://github.com/ybaleshwar353-ops/BAI-Social-Media-Automation) - compliant social drafts and comment-to-DM rules
- [BAI-FFmpeg-Tools](https://github.com/ybaleshwar353-ops/BAI-FFmpeg-Tools) - safe FFmpeg command builders