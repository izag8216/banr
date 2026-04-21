"""Composer for multi-line banners with title, subtitle, and borders."""

from __future__ import annotations

from .renderer import render


BORDER_CHARS = {
    "single": {"tl": "+", "tr": "+", "bl": "+", "br": "+", "h": "-", "v": "|"},
    "double": {"tl": "#", "tr": "#", "bl": "#", "br": "#", "h": "=", "v": "#"},
    "rounded": {"tl": "/", "tr": "\\", "bl": "\\", "br": "/", "h": "-", "v": "|"},
    "star": {"tl": "*", "tr": "*", "bl": "*", "br": "*", "h": "*", "v": "*"},
    "hash": {"tl": "#", "tr": "#", "bl": "#", "br": "#", "h": "#", "v": "#"},
}


def compose(
    title: str,
    subtitle: str = "",
    font: str = "block",
    fill: str | None = None,
    border: str | None = None,
    padding: int = 2,
) -> str:
    """Compose a banner with title, optional subtitle, and optional border.

    Args:
        title: Main title text.
        subtitle: Optional subtitle text.
        font: Font name for title.
        fill: Custom fill character.
        border: Border style ('single', 'double', 'rounded', 'star', 'hash', or None).
        padding: Horizontal padding inside border.

    Returns:
        Composed banner string.
    """
    title_art = render(title, font=font, fill=fill)
    lines = title_art.split("\n")

    if subtitle:
        lines.append("")
        lines.append(subtitle)

    if border is None:
        return "\n".join(lines)

    border_def = BORDER_CHARS.get(border, BORDER_CHARS["single"])
    max_width = max(len(line) for line in lines) if lines else 0
    inner_width = max_width + padding * 2

    result = []
    result.append(
        border_def["tl"] + border_def["h"] * inner_width + border_def["tr"]
    )
    for line in lines:
        padded = " " * padding + line.ljust(max_width) + " " * padding
        result.append(border_def["v"] + padded + border_def["v"])
    result.append(
        border_def["bl"] + border_def["h"] * inner_width + border_def["br"]
    )

    return "\n".join(result)


def list_borders() -> list[str]:
    """Return available border style names."""
    return sorted(BORDER_CHARS.keys())
