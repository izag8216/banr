"""CLI interface for banr."""

from __future__ import annotations

import click

from . import __version__
from .composer import compose, list_borders
from .fonts import list_fonts
from .formatters import FORMATTERS, format_output
from .renderer import render


@click.group()
@click.version_option(version=__version__, prog_name="banr")
def cli():
    """banr -- ASCII Banner & Text Art Generator."""


@cli.command()
@click.argument("text")
@click.option("--font", "-f", default="block", help="Font name (default: block)")
@click.option("--fill", "-c", default=None, help="Custom fill character")
@click.option("--output", "-o", "output_fmt", default="plain", help="Output format")
@click.option("--width", "-w", type=int, default=None, help="Max width")
def render_cmd(text: str, font: str, fill: str | None, output_fmt: str, width: int | None):
    """Render TEXT as ASCII art."""
    if output_fmt != "plain":
        result = format_output(text, output=output_fmt, font=font, fill=fill)
    else:
        result = render(text, font=font, fill=fill, width=width)
    click.echo(result)


@cli.command()
@click.option("--title", "-t", required=True, help="Title text")
@click.option("--subtitle", "-s", default="", help="Subtitle text")
@click.option("--font", "-f", default="block", help="Font name")
@click.option("--fill", "-c", default=None, help="Custom fill character")
@click.option("--border", "-b", default=None, help="Border style")
@click.option("--padding", "-p", type=int, default=2, help="Border padding")
def compose_cmd(title: str, subtitle: str, font: str, fill: str | None, border: str | None, padding: int):
    """Compose a banner with title, subtitle, and optional border."""
    result = compose(title, subtitle=subtitle, font=font, fill=fill, border=border, padding=padding)
    click.echo(result)


@cli.command("fonts")
def list_fonts_cmd():
    """List available fonts."""
    fonts = list_fonts()
    click.echo(f"{'Font':<12} {'Height':<8} {'Characters'}")
    click.echo("-" * 35)
    for f in fonts:
        click.echo(f"{f['name']:<12} {f['height']:<8} {f['chars']}")


@cli.command("preview")
@click.argument("text")
@click.option("--fill", "-c", default=None, help="Custom fill character")
def preview_cmd(text: str, fill: str | None):
    """Preview TEXT in all available fonts."""
    fonts = list_fonts()
    for f in fonts:
        click.echo(f"--- {f['name']} ---")
        result = render(text, font=f["name"], fill=fill)
        click.echo(result)
        click.echo()


@cli.command("borders")
def list_borders_cmd():
    """List available border styles."""
    borders = list_borders()
    click.echo("Available border styles:")
    for b in borders:
        click.echo(f"  {b}")


@cli.command("formats")
def list_formats_cmd():
    """List available output formats."""
    click.echo("Available output formats:")
    for name in sorted(FORMATTERS.keys()):
        click.echo(f"  {name}")


if __name__ == "__main__":
    cli()
