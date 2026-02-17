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

# Library

When you need to understand external dependencies (CLI tools, libraries, frameworks, obscure stdlib APIs), **clone the source repo and grep it** instead of web searching. Source code is authoritative; web results are secondhand.

- Read .claude/supplementary/library.md before investigating any external dependency
- Use this approach FIRST, before web search
