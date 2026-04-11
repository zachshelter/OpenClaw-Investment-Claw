# Errors

Command failures and integration errors.

---

## [ERR-20260411-001] search-command

**Logged**: 2026-04-11T15:05:34+00:00
**Priority**: low
**Status**: resolved
**Area**: docs

### Summary
Tried to use `rg` for workspace-wide skill text search before confirming availability, and the command failed because ripgrep was not yet installed.

### Error
```
zsh:1: command not found: rg
```

### Context
- Command attempted: `rg -n ... skills/...`
- Task: standardize field naming across multiple skill files
- Immediate fallback: use Python or `grep/find`
- Follow-up: installed ripgrep successfully with Homebrew

### Suggested Fix
Check tool availability first, or install ripgrep before relying on `rg` for workspace-wide searches.

### Metadata
- Reproducible: no
- Related Files: skills/

### Resolution
- **Resolved**: 2026-04-11T15:10:30+00:00
- **Notes**: Installed `ripgrep` via Homebrew and verified `rg --version` works.

---
