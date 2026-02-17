#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["click"]
# ///

"""Check if required dependencies are installed."""

import shutil
import subprocess
import sys
from pathlib import Path
import click


def check_command(name: str, version_flag: str = "--version") -> tuple[bool, str | None]:
    """Check if a command is available and get its version.

    Args:
        name: Command name
        version_flag: Flag to get version (default: --version)

    Returns:
        Tuple of (is_available, version_string)
    """
    if not shutil.which(name):
        return False, None

    try:
        result = subprocess.run(
            [name, version_flag],
            capture_output=True,
            text=True,
            timeout=5,
        )
        version = result.stdout.strip() or result.stderr.strip()
        # Get first line only
        version = version.split("\n")[0] if version else "installed"
        return True, version
    except Exception:
        return True, "version unknown"


def detect_project_type(project_dir: Path) -> list[str]:
    """Detect project type based on files present.

    Args:
        project_dir: Project directory to check

    Returns:
        List of detected project types
    """
    types = []

    if (project_dir / "package.json").exists():
        types.append("node")
    if (project_dir / "bunfig.toml").exists():
        types.append("bun")
    if (project_dir / "pyproject.toml").exists():
        types.append("python")
    if (project_dir / "Cargo.toml").exists():
        types.append("rust")
    if (project_dir / "go.mod").exists():
        types.append("go")

    return types


@click.command()
@click.option("--project-dir", "-d", type=click.Path(exists=True), default=".", help="Project directory to check")
def main(project_dir: str):
    """Check if required dependencies are installed for the current project."""
    project_path = Path(project_dir).resolve()
    project_types = detect_project_type(project_path)

    if not project_types:
        click.echo("ℹ️  No recognized project files found (package.json, pyproject.toml, etc.)")
        click.echo("Checking common development tools...\n")

    # Common tools to check
    tools = {
        "git": ("--version", "Version control"),
        "node": ("--version", "Node.js runtime"),
        "npm": ("--version", "Node.js package manager"),
        "npx": ("--version", "Node.js package runner"),
    }

    # Add project-specific tools
    if "node" in project_types or "bun" in project_types:
        tools["bun"] = ("--version", "Bun runtime (optional)")

    if "python" in project_types:
        tools["python"] = ("--version", "Python runtime")
        tools["uv"] = ("--version", "Python package manager (uv)")

    if "rust" in project_types:
        tools["cargo"] = ("--version", "Rust package manager")
        tools["rustc"] = ("--version", "Rust compiler")

    if "go" in project_types:
        tools["go"] = ("version", "Go toolchain")

    # Check all tools
    click.echo("Dependency Check")
    click.echo("=" * 60)
    click.echo()

    if project_types:
        click.echo(f"Detected project type(s): {', '.join(project_types)}")
        click.echo()

    all_ok = True
    for tool, (flag, description) in tools.items():
        available, version = check_command(tool, flag)
        if available:
            click.echo(f"✅ {tool:15} {description:30} {version}")
        else:
            click.echo(f"❌ {tool:15} {description:30} NOT FOUND")
            all_ok = False

    click.echo()
    click.echo("=" * 60)

    if all_ok:
        click.echo("✅ All required dependencies are installed!")
        sys.exit(0)
    else:
        click.echo("❌ Some dependencies are missing. Please install them to continue.")
        click.echo()
        click.echo("Installation instructions:")
        click.echo("  Node.js: https://nodejs.org")
        click.echo("  Bun: https://bun.sh")
        click.echo("  Python uv: https://docs.astral.sh/uv/")
        click.echo("  Rust: https://rustup.rs")
        click.echo("  Go: https://go.dev/doc/install")
        sys.exit(1)


if __name__ == "__main__":
    main()
