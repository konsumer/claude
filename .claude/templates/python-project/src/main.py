#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["click"]
# ///

"""Main entry point for the application."""

import click


@click.command()
@click.option('--name', default='World', help='Name to greet')
def main(name: str) -> None:
    """Simple greeting program."""
    click.echo(f'Hello, {name}!')


if __name__ == '__main__':
    main()
