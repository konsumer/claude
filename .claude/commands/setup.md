# Setup Command

## Description
Initialize a new project from templates or set up an existing project with dependencies.

## Usage
```
/setup [template-name]
/setup
```

## Templates Available

Located in `.claude/templates/`:

1. **node-project** - Basic Node.js project with npm scripts
2. **python-project** - Python project with uv and pytest
3. **bun-project** - Bun/TypeScript project
4. **fullstack-web** - Express backend + Vite frontend

## Behavior

### With Template Name
1. Copy template files to current directory
2. Update project name in configuration files
3. Install dependencies
4. Initialize git if not already a repo
5. Show next steps

### Without Template (Existing Project)
1. Detect project type
2. Install dependencies using appropriate package manager
3. Verify setup is complete
4. Show available commands

## Setup Workflow

### New Project from Template
```bash
# 1. Copy template files
cp -r .claude/templates/[template]/* .

# 2. Update project name (user will be prompted)
# - package.json: "name" field
# - pyproject.toml: [project].name
# - README.md: title

# 3. Install dependencies
npm install  # or bun install, uv sync

# 4. Initialize git
git init
git add .
git commit -m "Initial commit from template"
```

### Existing Project Setup
```bash
# Detect project type and install dependencies

# Node.js
npm install

# Bun
bun install

# Python
uv sync
```

## Post-Setup Checklist

After setup, verify:
- [ ] Dependencies installed successfully
- [ ] Test command works (`npm test`, `bun test`, `uv run pytest`)
- [ ] Formatting works (`npm run fmt`, `uv run black`)
- [ ] Project starts (`npm start`, `bun start`, `uv run src/main.py`)

## Customization

### Common Modifications
- Add/remove dependencies
- Configure linters and formatters
- Set up CI/CD workflows
- Add environment variables (.env)
- Configure database connections

### File Structure
Keep the following structure for consistency:
```
project/
├── src/           # Source code
├── tests/         # Test files
├── docs/          # Documentation
├── .claude/       # Claude Code configuration
├── .github/       # GitHub workflows (if applicable)
├── README.md      # Project documentation
└── package.json   # Node.js config (or pyproject.toml for Python)
```

## Environment Setup

### Node.js/Bun
```bash
# Install Node.js: https://nodejs.org
# Install Bun: https://bun.sh
# Verify installation
node --version
npm --version
bun --version
```

### Python
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify installation
uv --version
python --version
```
