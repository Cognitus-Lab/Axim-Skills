# Create an AXIM Skill

## Required Location

Create one directory per skill:

```text
skills/my-skill/SKILL.md
```

## Frontmatter Format

```markdown
---
name: my-skill
description: Clear one-sentence description of when and why to use this skill.
keywords:
  - primary task
  - alternative phrase
  - domain term
---

# My Skill

Detailed instructions for the agent.
```

## Metadata Rules

| Field | Requirement |
|-------|-------------|
| `name` | Lowercase, hyphenated, unique, and descriptive |
| `description` | One sentence explaining the use case and scope |
| `keywords` | Three to ten specific phrases that match likely user wording |

## Skill Body

The body should give the agent operational guidance:

1. Define the goal and intended outcome.
2. Identify required inputs and missing-information rules.
3. Specify the workflow and decision boundaries.
4. Add safety, validation, and failure-handling guidance.
5. Define the final response or artifact format.

Use imperative instructions, stable terminology, and concrete examples. Do not place secrets or credentials in skill text.

## Example

```markdown
---
name: release-notes
description: Draft release notes from commits, pull requests, and user-facing changes.
keywords:
  - release notes
  - changelog
  - version summary
  - PR summary
---

# Release Notes

## Workflow

1. Determine the target version and repository.
2. Collect commits and pull requests since the previous release.
3. Group changes as features, fixes, documentation, and maintenance.
4. Remove implementation-only noise unless it affects users.
5. Validate every claim against the source changes.

## Output

Write a concise Markdown changelog with headings and links to relevant commits or pull requests.
```

## Validation Before Submission

- Test skill activation with `window.axim.skillsMatch()`.
- Use wording from real requests in the keyword list.
- Verify the body does not duplicate the description as the only content.
- Preview links, code fences, and tables.
- Re-load the skill and test with at least three prompt variations.
