# Installation and Usage

## Installation From a Local Checkout

Clone the repository and install a plugin from the filesystem:

```bash
git clone https://github.com/Cognitus-Lab/Axim-Skills.git
```

Within AXIM, install a plugin by passing the plugin directory to the plugin manager:

```js
window.axim.pluginsInstall('/absolute/path/to/Axim-Skills/plugins/skill-creator')
```

Install a standalone skill directory with:

```js
window.axim.skillsInstall('/absolute/path/to/Axim-Skills/skills/github')
```

## Verify Installed Plugins and Skills

```js
// List plugins and loaded metadata
window.axim.pluginsList()

// Read MCP configuration for a plugin
window.axim.pluginsGetMcp('github')

// List skills loaded in AXIM
window.axim.skillsList()

// Test which skills match a message
window.axim.skillsMatch('Review this pull request for correctness')
```

## Reloading After Changes

```js
window.axim.pluginsReload()
window.axim.skillsReload()
```

Use reload after editing `SKILL.md`, changing plugin manifests, or modifying MCP configuration.

## Uninstall

```js
window.axim.pluginsUninstall('plugin-name')
window.axim.skillsUninstall('skill-name')
```

User-installed skills can be removed through the skill manager. Protect system-provided skills from accidental removal.

## MCP Configuration

Connect the root catalog server:

```json
{
  "mcpServers": {
    "axim-skills": {
      "command": "python3",
      "args": ["/absolute/path/to/Axim-Skills/mcp_server.py"]
    }
  }
}
```

The root server exposes:

- `axim_list_skills` — browse skill names and descriptions
- `axim_get_skill` — read a complete `SKILL.md` definition
- `axim_list_plugins` — list plugin manifests and MCP tool catalogs
- `axim_call_plugin_tool` — call a tool from an active plugin

## Troubleshooting

| Symptom | Check |
|---------|-------|
| Skill does not activate | Confirm `name`, `description`, and `keywords` exist in frontmatter; reload skills; test with `skillsMatch()` |
| Plugin is not listed | Confirm `.axim-plugin/plugin.json` exists and `name` is valid |
| MCP tool is unavailable | Confirm plugin `mcp.json`, command paths, Python dependencies, and plugin capabilities |
| Changes do not appear | Restart or call the relevant reload API |
| MCP process fails to start | Run `python3 mcp_server.py` directly and check stderr output |

## Security

- Treat repository and plugin code as executable content.
- Review scripts and MCP server commands before installation.
- Never commit secrets, API keys, credentials, or private tokens.
- Limit plugin permissions to the capabilities the plugin actually requires.
