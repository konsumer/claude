# Claude Code Toolkit

A collection of configurations, templates, and utilities to make Claude Code more effective. Think of this as a "dotfiles" repo for working with Claude on software projects.

## What's Included

### 📁 Project Templates

Quick-start templates for common project types:
- **node-project** - Node.js with standard npm scripts
- **python-project** - Python with uv and pytest
- **bun-project** - Bun/TypeScript setup
- **c-project** - C with CMake, FetchContent, and Makefile
- **fullstack-web** - Qwik fullstack app (frontend + backend)
- **cloudflare-worker** - Qwik app for Cloudflare Workers/Pages

### 🔧 Build Utilities

Python utilities for cross-platform automation:
- `bash()` - Execute shell commands safely
- `info()`, `error()` - Consistent logging
- `ensure_repo()` - Clone and checkout git repositories
- `ScriptError` - Exception handling for scripts

### 📚 Library Management

System for managing external dependency source code:
- Clone dependency repos for authoritative answers
- Version management and checkout
- Document locations of interest

### 🎯 Commands

Pre-configured commands for common tasks:
- `/setup` - Initialize new projects from templates
- `/test` - Run tests with appropriate framework
- `/lint` - Check and fix code formatting
- `/refactor` - Systematic deep refactoring

### 🛠️ Skills

Specialized capabilities:
- **frontend-dev** - Web development with hot reload
- **page-diff** - Visual regression testing
- **skill-creator** - Create new skills
- And more...

### 📜 Scripts

Automation scripts:
- `setup_project.py` - Initialize from templates
- `check_deps.py` - Verify required tools are installed

## Quick Start

### For a New Project

1. **Choose a template and set up:**
   ```bash
   uv run .claude/scripts/setup_project.py node-project
   ```

2. **Install dependencies:**
   ```bash
   npm install  # or: bun install, uv sync
   ```

3. **Verify setup:**
   ```bash
   uv run .claude/scripts/check_deps.py
   ```

### For Existing Projects

1. **Copy this toolkit to your project:**
   ```bash
   cp -r .claude/ your-project/
   cp CLAUDE.md your-project/
   cp .editorconfig your-project/
   cp .prettierrc your-project/
   ```

2. **Add to .gitignore:**
   ```
   !.claude/
   !CLAUDE.md
   .claude/library/
   ```

3. **Customize CLAUDE.md** for your project's specific needs

## Usage

### Available Commands

All commands can be invoked with `/command-name`:

- `/setup [template]` - Initialize new project
- `/test` - Run project tests
- `/lint [--fix]` - Check/fix code formatting
- `/refactor <description>` - Systematic refactoring

### Available Skills

- `/frontend-dev` - Web development workflow
- `/page-diff` - Visual regression testing
- `/skill-creator` - Create new skills

See `.claude/commands/` and `.claude/skills/` for full documentation.

## File Structure

```
.
├── .claude/
│   ├── commands/           # Custom commands
│   ├── skills/             # Specialized skills
│   ├── scripts/            # Automation scripts
│   ├── templates/          # Project templates
│   └── supplementary/      # Additional documentation
├── build_utils/            # Python utility library
├── CLAUDE.md               # Project instructions for Claude
├── .editorconfig           # Editor formatting rules
└── .prettierrc            # JavaScript formatting config
```

## Customization

### Adding Your Own Templates

1. Create a new directory in `.claude/templates/your-template/`
2. Add project files
3. Use `project-name` as placeholder in config files
4. Test with `setup_project.py`

### Adding Commands

Create `.claude/commands/your-command.md` with:
- Description
- Usage
- Behavior details
- Examples

### Adding Skills

See `/skill-creator` for guidance on creating new skills.

## Philosophy

### Code Over Configuration
- Use standard tools (npm, pytest, prettier)
- Minimal configuration files
- Leverage tool defaults

### Automation in Python
- Cross-platform portability
- Use `uv` for dependency management
- Follow patterns in `build_utils`

### Consistency
- Standard formatting (Prettier, Black)
- Conventional npm scripts (`start`, `test`, `fmt`)
- Clear error messages

### Source Code as Documentation
- Clone external dependencies to `.claude/library/`
- Read source code for authoritative answers
- Document findings in NOTES.md

## Requirements

### Essential
- [uv](https://docs.astral.sh/uv/) - Python package manager
- [git](https://git-scm.com/) - Version control

### Optional (based on project type)
- [Node.js](https://nodejs.org) - For JavaScript projects
- [Bun](https://bun.sh) - Alternative JavaScript runtime
- [Python 3.11+](https://python.org) - For Python projects

## Contributing

This toolkit is designed to be copied and customized for each project. Improvements and additions are welcome!

## License

MIT - Feel free to use, modify, and distribute as needed.
