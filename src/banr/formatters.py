"""Output formatters for wrapped ASCII art output."""

from __future__ import annotations

from .renderer import render


def plain(text: str, font: str = "block", fill: str | None = None) -> str:
    """Plain ASCII art output."""
    return render(text, font=font, fill=fill)


def python_docstring(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output as Python docstring/comment."""
    art = render(text, font=font, fill=fill)
    lines = art.split("\n")
    return "\n".join(f'# {line}' for line in lines)


def js_comment(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output as JavaScript block comment."""
    art = render(text, font=font, fill=fill)
    lines = art.split("\n")
    out = ["/*"]
    for line in lines:
        out.append(f" * {line}")
    out.append(" */")
    return "\n".join(out)


def shell_echo(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output as shell echo commands."""
    art = render(text, font=font, fill=fill)
    lines = art.split("\n")
    return "\n".join(f'echo \'{line}\'' for line in lines)


def html_pre(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output in HTML <pre> tags."""
    art = render(text, font=font, fill=fill)
    return f"<pre>\n{art}\n</pre>"


def markdown_code(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output in markdown code block."""
    art = render(text, font=font, fill=fill)
    return f"```\n{art}\n```"


def c_comment(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output as C-style block comment."""
    art = render(text, font=font, fill=fill)
    lines = art.split("\n")
    out = ["/*"]
    for line in lines:
        out.append(f" * {line}")
    out.append(" */")
    return "\n".join(out)


def css_comment(text: str, font: str = "block", fill: str | None = None) -> str:
    """Wrap output as CSS comment."""
    art = render(text, font=font, fill=fill)
    return f"/*\n{art}\n*/"


FORMATTERS = {
    "plain": plain,
    "python": python_docstring,
    "js": js_comment,
    "shell": shell_echo,
    "html": html_pre,
    "markdown": markdown_code,
    "c": c_comment,
    "css": css_comment,
}


def format_output(
    text: str,
    output: str = "plain",
    font: str = "block",
    fill: str | None = None,
) -> str:
    """Format ASCII art with the specified output wrapper.

    Args:
        text: Text to render.
        output: Output format name.
        font: Font name.
        fill: Custom fill character.

    Returns:
        Formatted ASCII art string.
    """
    if output not in FORMATTERS:
        raise ValueError(
            f"Unknown output format '{output}'. Available: {', '.join(sorted(FORMATTERS.keys()))}"
        )
    return FORMATTERS[output](text, font=font, fill=fill)
