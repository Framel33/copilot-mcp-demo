# 📝 Creating Issues with GitHub CLI

## Basic Issue Creation

```bash
gh issue create \
  --title "Feature: Add user authentication" \
  --body "We need to implement user authentication with OAuth2" \
  --label "enhancement,priority:high"
```

## Issue with Assignee

```bash
gh issue create \
  --title "Bug: Fix navigation menu" \
  --body "Navigation menu is not responsive on mobile devices" \
  --assignee "@me" \
  --label "bug"
```

## Issue from File

```bash
gh issue create \
  --title "Documentation Update" \
  --body-file ./issue-template.md \
  --label "documentation"
```

## Interactive Mode

```bash
gh issue create
# Will prompt for title, body, labels, etc.
```

## Advanced: With Copilot + MCP

When using GitHub Copilot with MCP integration, you can:
1. Ask Copilot to analyze code issues
2. Generate detailed issue descriptions
3. Automatically create issues via CLI
4. Link issues to projects

Example workflow:
- Copilot identifies a bug in your code
- MCP provides context about the codebase
- CLI creates the issue automatically
- Issue appears in your GitHub Project board
