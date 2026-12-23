# Plugin Catalog

Plugins are installable bundles that combine metadata and optional runtime capabilities.

| Plugin | Version | Description | Skills | Capabilities | Source |
|--------|---------|-------------|--------|--------------|--------|
| `axim-engine` | 1.0.0 | AXIM Engine tools — manage agents, callbacks, sessions, events, and tool schemas. | 1 | skills, agents | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/axim-engine) |
| `axim-scan` | 1.0.0 | Enterprise static analysis, code security auditing, and bug detection engine for AXIM & Berry: scan repositories, workspaces, and code snippets for OWASP Top 10 vulnerabilities, CWE security flaws, code smells, and hardcoded secrets with automated remediation. | 1 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/axim-scan) |
| `bruno` | 1.0.0 | Run, test, and automate HTTP/REST/GraphQL/gRPC/WebSocket API endpoints in bulk from Berry. Execute requests, collections, and folders; import from OpenAPI/cURL; generate reports (JSON/JUnit/HTML); and manage environments. The CLI is built from the team's own source checkout or pulled from the internal mirror on demand. | 1 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/bruno) |
| `carla` | 1.0.0 | Vetted CARLA procedures (skills) for build, setup, Python API, ROS2, Scenic, ScenarioRunner, and Unreal 4/5/5.8. The skill catalog is vendored in this plugin (works with zero setup); live CARLA tools are proxied to a local carla-simulator/carla checkout when present. | 0 | — | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/carla) |
| `engineering-skill-library` | 1.0.0 | Safely discover, review, import, and apply external engineering Agent Skills in AXIM. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/engineering-skill-library) |
| `github` | 1.0.0 | Native GitHub integration for AXIM: inspect repositories, search code, manage issues, view and create pull requests, and clone repos directly. | 1 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/github) |
| `helix-foundry` | 1.0.0 | Enterprise ontology engine and data connector platform for AXIM: connect databases, tools, and documents into unified knowledge graphs with agentic drafting and analyst querying. | 18 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/helix-foundry) |
| `opencode-reasoning` | 1.0.0 | Specification-driven code generation, execution-based validation, critique, and repair. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/opencode-reasoning) |
| `openmath-reasoning` | 1.0.0 | Structured mathematical reasoning with derivation, executable checks, and answer verification. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/openmath-reasoning) |
| `plugin-creator` | 1.0.0 | Create AXIM plugins — bundles of skills, tools, MCP servers, and agents. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/plugin-creator) |
| `scientific-research-mode` | 1.0.0 | Rigorous end-to-end scientific research sessions with evidence, experiments, critique, provenance, and publication gates. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/scientific-research-mode) |
| `skill-creator` | 1.0.0 | Create new AXIM skills — define knowledge modules that extend the agent's capabilities. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/skill-creator) |
| `skill-installer` | 1.0.0 | Install, uninstall, and manage AXIM skills from local paths or repositories. | 1 | skills | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/skill-installer) |
| `sql` | 1.0.0 | SQL database management and dataset storage for AXIM: execute queries, import CSV/JSON datasets into SQL tables, inspect schemas, and export query results using local SQLite or remote databases. | 1 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/sql) |
| `task-engine` | 1.0.0 | Portable workstation task & activity telemetry engine (Nuuk Engine) that passively scopes PC usage into streamable ML/AI-ready JSONL/CSV datasets via MCP tools. | 1 | tools, skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/task-engine) |
| `terminal-mac` | 1.0.0 | Isolated macOS guest virtual machine with screen capture, keyboard and pointer automation, and MCP tools. | 1 | skills, mcp, scripts | [Plugin directory](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins/terminal-mac) |

## Plugin Structure

```text
my-plugin/
  .axim-plugin/
    plugin.json
  skills/
    my-skill/
      SKILL.md
  mcp.json
  agents/
  scripts/
  assets/
  README.md
```

## Manifest Example

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "What this plugin does",
  "author": "Your Name",
  "license": "MIT",
  "axim": { "minVersion": "1.0.0" },
  "capabilities": {
    "skills": true,
    "mcp": false,
    "agents": false,
    "scripts": false
  }
}
```
