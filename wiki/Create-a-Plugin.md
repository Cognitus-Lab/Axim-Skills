# Create an AXIM Plugin

## Directory Structure

```text
plugins/my-plugin/
  .axim-plugin/
    plugin.json
  skills/
  mcp.json
  agents/
  scripts/
  assets/
  README.md
```

Only the manifest is required. Add capability folders as the plugin needs them.

## Manifest

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "What this plugin does",
  "author": "Your Name",
  "license": "MIT",
  "repository": "https://github.com/Cognitus-Lab/Axim-Skills",
  "axim": { "minVersion": "1.0.0" },
  "capabilities": {
    "skills": true,
    "mcp": false,
    "agents": false,
    "scripts": false
  }
}
```

## Add Skills

Place `SKILL.md` packages below `skills/`. Plugin skills are discovered from the plugin directory and loaded through the normal skill loader.

## Add MCP Tools

Create `mcp.json` and implement a JSON-RPC server through stdio or a plugin-specific server entry point. Document every tool's purpose, input parameters, output format, and safety constraints.

## Add Agents

Place custom agent definitions in `agents/` when the plugin provides specialized roles or workflows. Test registration and lifecycle callbacks before release.

## Add Scripts

Place executable automation scripts in `scripts/`. Scripts should be deterministic, validate inputs, avoid destructive operations by default, and document required dependencies.

## Test Locally

```js
window.axim.pluginsInstall('/absolute/path/to/plugins/my-plugin')
window.axim.pluginsReload()
window.axim.pluginsList()
window.axim.pluginsGetMcp('my-plugin')
```

Also test direct skill matching and MCP tool discovery in a clean AXIM session.

## Submission Checklist

- Manifest name is unique and lowercase/hyphenated.
- Version and minimum AXIM version are accurate.
- README explains setup and usage.
- MCP commands use portable or clearly documented paths.
- No credentials are committed.
- Skills activate for representative prompts.
- Scripts and tools handle invalid input without unsafe defaults.
