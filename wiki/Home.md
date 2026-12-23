# AXIM Skills Wiki

**Official documentation for the AXIM Skills catalog.** AXIM Plugins for AXIM (Cognitus) are installable bundles that extend an agent with skills, MCP servers, agents, scripts, and assets.

## Start Here

- [Skill Catalog](Skill-Catalog) — browse all **819** skills with descriptions and source links
- [Plugin Catalog](Plugin-Catalog) — inspect bundled plugins and their capabilities
- [Installation and Usage](Installation-and-Usage) — install plugins and skills, verify them, and troubleshoot activation
- [Create a Skill](Create-a-Skill) — author a valid `SKILL.md` package
- [Create a Plugin](Create-a-Plugin) — package skills, MCP servers, agents, scripts, and assets
- [Architecture](Architecture) — understand skill matching and plugin loading

## What Is a Skill?

A skill is a knowledge module stored in a directory containing `SKILL.md`. The AXIM SkillLoader:

1. Reads skill metadata, including `name`, `description`, and `keywords`.
2. Scores user messages by keyword matches, skill-name matches, and description matches.
3. Injects the top two matching skills into the agent system prompt.
4. Gives the agent focused instructions for completing the requested task.

## What Is a Plugin?

A plugin is a distributable bundle containing a `.axim-plugin/plugin.json` manifest and optional skills, MCP configuration, agents, scripts, and assets.

```text
my-plugin/
  .axim-plugin/plugin.json
  skills/
    my-skill/
      SKILL.md
  mcp.json
  agents/
  scripts/
  assets/
  README.md
```

## Repository Layout

| Path | Purpose |
|------|---------|
| [`skills/`](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/skills) | Standalone skill packages |
| [`plugins/`](https://github.com/Cognitus-Lab/Axim-Skills/tree/main/plugins) | Bundled plugins and plugin-specific resources |
| [`mcp_server.py`](https://github.com/Cognitus-Lab/Axim-Skills/blob/main/mcp_server.py) | Root MCP server that exposes AXIM catalog tools |
| [`mcp.json`](https://github.com/Cognitus-Lab/Axim-Skills/blob/main/mcp.json) | MCP client configuration for the root server |
| [`README.md`](https://github.com/Cognitus-Lab/Axim-Skills/blob/main/README.md) | Repository overview and API reference |
| [`USER GUIDE.md`](https://github.com/Cognitus-Lab/Axim-Skills/blob/main/USER%20GUIDE.md) | Installation and usage instructions |

## How Skills Are Activated

The loader evaluates the latest user message against each loaded skill. Matching is additive: keyword matches receive more weight, skill-name matches receive the strongest explicit name match, and description words contribute partial matches. AXIM loads the highest-scoring skills rather than every skill, keeping prompts focused.

Avoid ambiguous keywords that match unrelated domains. Prefer 3–10 specific phrases that describe both the topic and the user intent.

## Popular Capability Areas

- **AXIM and Agent Engineering:** 96 skills
- **Artificial Intelligence and Machine Learning:** 44 skills
- **Business and Operations:** 46 skills
- **Cloud, Infrastructure, and DevOps:** 61 skills
- **Code Development and Software Engineering:** 129 skills
- **Consumer Apps and Services:** 32 skills
- **Cybersecurity and Compliance:** 6 skills
- **Data, Databases, and Analytics:** 41 skills
- **Design and Creative Media:** 51 skills
- **Developer Platforms and Integrations:** 13 skills
- **Finance, Banking, and Accounting:** 35 skills
- **General and Miscellaneous:** 89 skills
- **Marketing, Sales, and Growth:** 71 skills
- **Productivity and Collaboration:** 92 skills
- **Scientific Research and Engineering:** 13 skills
