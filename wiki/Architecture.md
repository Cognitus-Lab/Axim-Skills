# Architecture

## Plugin Loading

AXIM scans `~/.axim/plugins/installed/` and loads directories containing `.axim-plugin/plugin.json`.

1. Read plugin metadata and capabilities.
2. Discover plugin skills below `skills/`.
3. Register plugin MCP configuration when present.
4. Register custom agents and scripts.
5. Expose plugin metadata through `window.axim`.

## Skill Matching

The SkillLoader processes all loaded skills from system, user, and plugin sources.

- Keyword match: **+5** per matching keyword.
- Exact skill-name match: **+10**.
- Description-word match: **+1** per matching word.
- Top two skills are injected into the active prompt context.

The matching algorithm favors explicit and highly specific names and keywords. Broad words can create false matches, while 3–10 precise phrases improve activation reliability.

## MCP Integration

The repository includes a root stdio server and plugin-specific MCP servers.

```text
MCP Client
    |
    | JSON-RPC 2.0 over stdio
    v
AXIM MCP Server
    |  
    +--> axim_list_skills
    +--> axim_get_skill
    +--> axim_list_plugins
    +--> axim_call_plugin_tool
```

## Engine Systems

| System | Purpose |
|--------|---------|
| Events | Typed event bus with subscriptions, history, and audit trail |
| Callbacks | Lifecycle hooks around agent, model, and tool execution |
| Sessions | Scoped state storage for app, user, and temporary contexts |
| Runner | Execution engine separated from UI concerns |
| Agents | Sequential, parallel, loop, and tool-based multi-agent execution |
| Schema | JSON Schema validation for engine tools |

## Plugin API Reference

| Method | Purpose |
|--------|---------|
| `pluginsList()` | List installed plugins |
| `pluginsInstall(sourcePath)` | Install a plugin |
| `pluginsUninstall(name)` | Remove an installed plugin |
| `pluginsReload()` | Reload plugin definitions |
| `pluginsGetMcp(name)` | Return plugin MCP configuration |

## Skill API Reference

| Method | Purpose |
|--------|---------|
| `skillsList()` | List loaded skills |
| `skillsMatch(message)` | Score skills for a message |
| `skillsInstall(sourcePath)` | Install a standalone skill |
| `skillsUninstall(name)` | Remove a user skill |
| `skillsReload()` | Reload skill definitions |
