"""Core rendering engine for banr."""

from __future__ import annotations

import textwrap

from .fonts import get_font


def render(
    text: str,
    font: str = "block",
    fill: str | None = None,
    width: int | None = None,
) -> str:
    """Render text as ASCII art.

    Args:
        text: Text to render.
        font: Font name.
        fill: Custom fill character (replaces '#'). Pass None to keep '#'.
        width: Max output width. If set, wraps long lines.

    Returns:
        Rendered ASCII art as a string.
    """
    font_data = get_font(font)
    height = font_data["height"]
    chars = font_data["chars"]

    if not text:
        return ""

    text_upper = text.upper()
    rows: list[list[str]] = [[] for _ in range(height)]

    for ch in text_upper:
        if ch in chars:
            char_rows = chars[ch]
        elif " " in chars:
            char_rows = chars[" "]
        else:
            char_rows = [" " * 3] * height

        for i in range(height):
            row = char_rows[i] if i < len(char_rows) else " " * len(char_rows[0])
            rows[i].append(row)

    lines = []
    for row_parts in rows:
        line = " ".join(row_parts)
        if fill is not None and fill != "#":
            line = line.replace("#", fill)
        lines.append(line)

    result = "\n".join(lines)

    if width is not None and width > 0:
        wrapped = []
        for line in lines:
            wrapped.extend(textwrap.wrap(line, width=width))
        result = "\n".join(wrapped)

    return result


def measure(text: str, font: str = "block") -> dict:
    """Measure rendered text dimensions without full render.

    Returns:
        Dict with 'width' and 'height' keys.
    """
    font_data = get_font(font)
    height = font_data["height"]
    chars = font_data["chars"]

    total_width = 0
    for ch in text.upper():
        if ch in chars:
            char_rows = chars[ch]
            char_width = max(len(r) for r in char_rows) if char_rows else 1
        else:
            char_width = 3
        total_width += char_width + 1

    if total_width > 0:
        total_width -= 1

    return {"width": total_width, "height": height}
