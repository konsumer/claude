# Lint Command

## Description
Run linting and formatting checks on the codebase to ensure code quality and consistency.

## Usage
```
/lint [--fix]
```

## Behavior

### Default (Check Only)
- Run linters and formatters in check mode
- Report issues without modifying files
- Exit with error if issues found

### With --fix Flag
- Automatically fix issues where possible
- Format code according to project rules
- Report remaining issues that need manual fixes

## Project-Specific Linting

### JavaScript/TypeScript
- **Formatter:** Prettier (configured in `.prettierrc`)
- **Check:** `npx prettier --check .`
- **Fix:** `npx prettier --write .` or `npm run fmt`
- Uses standardjs-style formatting (no semicolons, single quotes)

### Python
- **Formatter:** ruff or black
- **Check:** `uv run ruff check .` or `uv run black --check .`
- **Fix:** `uv run ruff check --fix .` or `uv run black .`
- **Linter:** ruff (replaces pylint, flake8)

### Other Languages
- **C#:** dotnet format
- **Go:** gofmt, golint
- **Rust:** rustfmt, clippy
- **Shell:** shellcheck

## Linting Principles

### 1. Consistency Over Preference
- Follow project's existing style
- Don't change formatting rules mid-project
- Use configured tools, don't reinvent

### 2. Automate Formatting
- Never manually format code
- Always use `fmt` script or formatter
- Set up pre-commit hooks if desired

### 3. Fix Issues Early
- Run linter before committing
- Address issues as you write code
- Don't accumulate linting debt

### 4. Editor Integration
- Configure editor to format on save
- Show linting errors inline
- Use editor's built-in formatter when possible

## Configuration Files

### Prettier (.prettierrc)
Already configured with:
- No semicolons
- Single quotes
- 2-space indentation
- No trailing commas
- Very long line width (9999)

### EditorConfig (.editorconfig)
Already configured with:
- 2-space indentation
- Space-based indentation

### Python (pyproject.toml)
Add if needed:
```toml
[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W"]
ignore = ["E501"]

[tool.black]
line-length = 100
target-version = ['py311']
```

## Workflow

1. **Detect project type** from files present
2. **Find linting tools** in project config or use defaults
3. **Run checks** for all relevant file types
4. **Report results** with clear error messages
5. **If --fix:** Apply automatic fixes and re-check
6. **Summary:** Show what was fixed and what needs manual attention

## Common Issues

### JavaScript
- Missing semicolons → Auto-fixed by Prettier
- Inconsistent quotes → Auto-fixed by Prettier
- Trailing commas → Auto-fixed by Prettier
- Unused imports → Needs manual removal

### Python
- Line too long → Auto-fixed by black/ruff
- Import order → Auto-fixed by ruff
- Unused imports → Auto-fixed by ruff with --fix
- Type errors → Needs manual fix

## Pre-commit Hook (Optional)

Users can add to `.git/hooks/pre-commit`:
```bash
#!/bin/bash
npm run fmt
git add -u
```

Don't add this automatically - let user decide.
