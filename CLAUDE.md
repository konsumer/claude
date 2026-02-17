# CLAUDE.md

# Introduction

Put a clear description of your project here.

# Codebase Map

```
.
|-- .editorconfig // Generic formatting rules (indent, newlines)
|-- .prettierrc // formatting for javascript: standardjs
|-- .external // External repos cloned on demand by build scripts (gitignored)
|-- .github
| `-- workflows // Workflow stubs that call composite actions in ci/actions/
```

(put more here)

# Quick Start

To start a new project from a template:
```bash
uv run .claude/scripts/setup_project.py [template-name]
```

Available templates: `node-project`, `python-project`, `bun-project`, `fullstack-web`

To check if all required dependencies are installed:
```bash
uv run .claude/scripts/check_deps.py
```

# Languages

## Python

- _Always_ use uv: `uv run myscript.py`
- All automation should be written in Python instead of shell scripts. This is to ensure cross-platform portability
- An annotated python example is below. All python code should use these patterns:

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["click", "build_utils"]
#
# [tool.uv.sources]
# build_utils = { path = "RELATIVE_PATH/build_utils", editable = true }
# ///

# Always use uv inline dependencies and a uv shebang

from pathlib import Path
import click
from build_utils import bash, info, error, ScriptError, ensure_repo

SCRIPT_DIR = Path(__file__).parent.resolve()


@click.command()  # Always use Click. Always make --help informative
def main():
    # Use ensure_repo() to clone/checkout git repos. Takes a destination path, git url, and tag
    ensure_repo("out_dir/my_dependency", "https://github.com/my/dependency", "v0.1.0")

    # Use bash() to run shell commands. *Always* shift complexity out of bash and into python.
    # bash() should be used for invoking external tools or commands with no python equivalent.
    # Everything else (including interpreting the results of shell commands) should be done in python
    bash("gcc ...", directory=SCRIPT_DIR)

    # Use info() for status messages. Don't go overboard, only emit status message for significant milestones in the script
    info("successfully build my_dependency")


if __name__ == "__main__":
    # Always use this pattern for calling main()
    try:
        main()
    except ScriptError as e:  # Raise a ScriptError anywhere in the script to crash if something goes wrong. Fail fast!
        error(f"Fatal: {e}")
        exit(1)
```

## Javascript

- Try to use `npx` as much as possible
- Record reusaable tasks in `scripts`
- `start` script is general "start this project with reasonable defaults"
- `test` script is general "test this project with reasonable defaults" it should use the no-dependencies `node --test` runtime, and not need jest/vitest/etc
- `fmt` script should format code with `npx -y prettier -w .` for standardjs formatting.

## C

- Use **CMake** for building (minimum version 3.14)
- Use **FetchContent** for dependencies instead of git submodules
- Code style: StandardJS-inspired (2 spaces, no tabs) enforced with clang-format
- Wrap common tasks in a **self-documenting Makefile**
- An annotated example is below. All C projects should follow these patterns:

```c
// Always include guards in headers
#ifndef PROJECT_H
#define PROJECT_H

// Use clear function documentation
/**
 * Add two integers
 * @param a First integer
 * @param b Second integer
 * @return Sum of a and b
 */
int add(int a, int b);

#endif // PROJECT_H
```

**CMakeLists.txt structure:**
```cmake
cmake_minimum_required(VERSION 3.14)
project(project-name VERSION 1.0.0 LANGUAGES C)

# Always set C standard
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

# Use FetchContent for dependencies
include(FetchContent)
FetchContent_Declare(
  libname
  GIT_REPOSITORY https://github.com/user/repo.git
  GIT_TAG v1.0.0
)
FetchContent_MakeAvailable(libname)
```

**Makefile conventions:**
- Use `make help` as default target to show all available commands
- Color output for better visibility
- Self-documenting targets with `##` comments
- Common targets: `build`, `test`, `run`, `fmt`, `clean`

# Testing

## Principles

1. **Write tests for new features** - Add tests alongside new functionality
2. **Run tests before refactoring** - Ensure baseline works before changes
3. **Keep tests simple** - Test behavior, not implementation details
4. **Fast feedback** - Use watch mode and run tests frequently

## Test Structure

**Node.js:** Use built-in `node:test` runner (no dependencies needed)
```javascript
import { test } from 'node:test'
import assert from 'node:assert'

test('describes behavior', () => {
  assert.strictEqual(actual, expected)
})
```

**Python:** Use pytest for clarity
```python
def test_describes_behavior():
    assert actual == expected
```

**Bun:** Use built-in test runner
```typescript
import { test, expect } from 'bun:test'

test('describes behavior', () => {
  expect(actual).toBe(expected)
})
```

## Running Tests

Use the `/test` command or run directly:
- Node: `npm test` or `node --test`
- Python: `uv run pytest`
- Bun: `bun test`

# Error Handling

## Principles

1. **Fail fast** - Catch errors early and exit with clear messages
2. **Provide context** - Include relevant information in error messages
3. **Don't hide errors** - Let exceptions bubble up with useful context
4. **Validate at boundaries** - Check user input and external data

## Patterns

**Python:**
```python
# Raise ScriptError for fatal errors in automation scripts
if not critical_file.exists():
    raise ScriptError(f"Required file not found: {critical_file}")

# Use standard exceptions for library code
if value < 0:
    raise ValueError(f"Expected positive value, got {value}")
```

**JavaScript:**
```javascript
// Throw descriptive errors
if (!config.apiKey) {
  throw new Error('API key is required in config')
}

// Validate early
function processData(data) {
  if (!Array.isArray(data)) {
    throw new TypeError('data must be an array')
  }
  // ... process
}
```

# Debugging

## Approaches

1. **Read error messages carefully** - They usually tell you exactly what's wrong
2. **Check the basics first** - File paths, permissions, environment variables
3. **Isolate the problem** - Create minimal reproduction
4. **Use print/log debugging** - Simple and effective
5. **Read the source** - For external dependencies, clone and grep the repo

## Common Issues

**File not found:**
- Check absolute vs relative paths
- Verify working directory
- Check file permissions

**Import/module errors:**
- Check dependency is installed
- Verify import path is correct
- Check for circular dependencies

**Test failures:**
- Run single test in isolation
- Check test setup/teardown
- Verify test data is correct

# Common Workflows

## Starting a New Project

1. Choose a template: `node-project`, `python-project`, `bun-project`, or `fullstack-web`
2. Run setup: `uv run .claude/scripts/setup_project.py [template]`
3. Install dependencies
4. Verify setup: `uv run .claude/scripts/check_deps.py`
5. Start coding!

## Adding a Feature

1. Write tests for the new behavior (TDD approach)
2. Implement the feature
3. Run tests: `/test`
4. Format code: `/lint --fix` or `npm run fmt`
5. Commit changes

## Refactoring

1. Run existing tests to establish baseline
2. Use `/refactor` command for systematic changes
3. Refactor incrementally, testing after each change
4. Update tests if behavior changes
5. Verify all tests pass

## Debugging an Issue

1. Reproduce the problem consistently
2. Read error messages and stack traces
3. Add logging/print statements to narrow down location
4. Check recent changes (git log, git diff)
5. Use debugger if needed (node inspect, pdb)
6. Fix and add test to prevent regression

# Library

When you need to understand external dependencies (CLI tools, libraries, frameworks, obscure stdlib APIs), **clone the source repo and grep it** instead of web searching. Source code is authoritative; web results are secondhand.

- Read .claude/supplementary/library.md before investigating any external dependency
- Use this approach FIRST, before web search
