"""Build utilities for cross-platform automation scripts."""

import subprocess
import sys
from pathlib import Path
from typing import Optional


class ScriptError(Exception):
    """Raised when a script encounters a fatal error."""
    pass


def info(message: str) -> None:
    """Print an informational message to stdout.

    Args:
        message: The message to display
    """
    print(f"ℹ️  {message}", file=sys.stdout)


def error(message: str) -> None:
    """Print an error message to stderr.

    Args:
        message: The error message to display
    """
    print(f"❌ {message}", file=sys.stderr)


def bash(
    command: str,
    directory: Optional[Path] = None,
    check: bool = True,
    capture_output: bool = False,
) -> subprocess.CompletedProcess:
    """Execute a shell command.

    Args:
        command: The command to execute
        directory: Working directory for the command (defaults to current directory)
        check: If True, raise ScriptError on non-zero exit code
        capture_output: If True, capture stdout and stderr

    Returns:
        CompletedProcess object with returncode, stdout, stderr

    Raises:
        ScriptError: If command fails and check=True
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=directory,
            check=check,
            capture_output=capture_output,
            text=True,
        )
        return result
    except subprocess.CalledProcessError as e:
        raise ScriptError(f"Command failed: {command}\n{e.stderr if e.stderr else ''}") from e


def ensure_repo(
    dest_path: Path | str,
    git_url: str,
    tag: Optional[str] = None,
    branch: Optional[str] = None,
) -> None:
    """Ensure a git repository is cloned and checked out to the correct version.

    Args:
        dest_path: Destination directory for the repository
        git_url: Git repository URL
        tag: Optional tag to checkout
        branch: Optional branch to checkout (ignored if tag is provided)

    Raises:
        ScriptError: If git operations fail
    """
    dest_path = Path(dest_path)

    if not dest_path.exists():
        info(f"Cloning {git_url} to {dest_path}")
        bash(f"git clone {git_url} {dest_path}")

    # Fetch latest changes
    bash("git fetch --all --tags", directory=dest_path)

    # Checkout the requested version
    if tag:
        info(f"Checking out tag {tag}")
        bash(f"git checkout {tag}", directory=dest_path)
    elif branch:
        info(f"Checking out branch {branch}")
        bash(f"git checkout {branch}", directory=dest_path)
        bash("git pull", directory=dest_path)
    else:
        info("No tag or branch specified, using current HEAD")


__all__ = ["bash", "info", "error", "ScriptError", "ensure_repo"]
