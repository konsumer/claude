#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["click"]
# ///

"""Initialize a new project from templates."""

import shutil
import sys
from pathlib import Path
import click


SCRIPT_DIR = Path(__file__).parent.resolve()
TEMPLATES_DIR = SCRIPT_DIR.parent / "templates"


def get_available_templates():
    """Get list of available templates."""
    if not TEMPLATES_DIR.exists():
        return []
    return [d.name for d in TEMPLATES_DIR.iterdir() if d.is_dir()]


def copy_template(template_name: str, dest_dir: Path):
    """Copy template files to destination directory.

    Args:
        template_name: Name of the template to copy
        dest_dir: Destination directory
    """
    template_dir = TEMPLATES_DIR / template_name
    if not template_dir.exists():
        raise FileNotFoundError(f"Template not found: {template_name}")

    # Copy all files from template
    for item in template_dir.rglob("*"):
        if item.is_file():
            relative_path = item.relative_to(template_dir)
            dest_path = dest_dir / relative_path
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest_path)
            click.echo(f"  Created: {relative_path}")


def update_project_name(dest_dir: Path, project_name: str):
    """Update project name in configuration files.

    Args:
        dest_dir: Project directory
        project_name: New project name
    """
    # Update package.json
    package_json = dest_dir / "package.json"
    if package_json.exists():
        content = package_json.read_text()
        content = content.replace('"name": "project-name"', f'"name": "{project_name}"')
        content = content.replace('"name": "fullstack-project"', f'"name": "{project_name}"')
        package_json.write_text(content)
        click.echo(f"  Updated: package.json")

    # Update pyproject.toml
    pyproject = dest_dir / "pyproject.toml"
    if pyproject.exists():
        content = pyproject.read_text()
        content = content.replace('name = "project-name"', f'name = "{project_name}"')
        pyproject.write_text(content)
        click.echo(f"  Updated: pyproject.toml")

    # Update README.md
    readme = dest_dir / "README.md"
    if readme.exists():
        content = readme.read_text()
        content = content.replace("# Project Name", f"# {project_name}")
        content = content.replace("# Fullstack Web Application", f"# {project_name}")
        readme.write_text(content)
        click.echo(f"  Updated: README.md")


@click.command()
@click.argument("template", required=False)
@click.option("--name", "-n", help="Project name (defaults to current directory name)")
@click.option("--dest", "-d", type=click.Path(), help="Destination directory (defaults to current directory)")
def main(template: str | None, name: str | None, dest: str | None):
    """Initialize a new project from a template.

    TEMPLATE: Template name (node-project, python-project, bun-project, fullstack-web)

    If no template is specified, shows available templates.
    """
    templates = get_available_templates()

    if not templates:
        click.echo("❌ No templates found in .claude/templates/", err=True)
        sys.exit(1)

    # Show available templates if none specified
    if not template:
        click.echo("Available templates:")
        for t in templates:
            click.echo(f"  - {t}")
        click.echo("\nUsage: setup_project.py TEMPLATE")
        sys.exit(0)

    # Validate template
    if template not in templates:
        click.echo(f"❌ Unknown template: {template}", err=True)
        click.echo(f"Available templates: {', '.join(templates)}", err=True)
        sys.exit(1)

    # Determine destination
    dest_dir = Path(dest) if dest else Path.cwd()
    dest_dir.mkdir(parents=True, exist_ok=True)

    # Determine project name
    if not name:
        name = dest_dir.name

    click.echo(f"🚀 Setting up {template} project: {name}")
    click.echo()

    # Copy template
    click.echo("Copying template files...")
    copy_template(template, dest_dir)
    click.echo()

    # Update project name
    click.echo("Updating project configuration...")
    update_project_name(dest_dir, name)
    click.echo()

    # Show next steps
    click.echo("✅ Project setup complete!")
    click.echo()
    click.echo("Next steps:")
    if template in ["node-project", "bun-project", "fullstack-web"]:
        click.echo("  1. npm install  (or bun install)")
        click.echo("  2. npm start")
    elif template == "python-project":
        click.echo("  1. uv sync")
        click.echo("  2. uv run src/main.py")


if __name__ == "__main__":
    main()
