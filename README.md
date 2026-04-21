![banr](assets/banner.svg)

**[日本語](README.ja.md)**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-107%20passing-brightgreen?style=flat-square)](tests/)

Render text as ASCII art banners from your terminal. 11 built-in fonts, custom fill characters, borders, and 8 output formats.

```bash
banr render "MyTool" --font block --fill "#"
banr render "v1.0" --output python
banr compose --title "Tool" --subtitle "v1.0" --border double
```

## Features

- **11 built-in fonts** -- block, slant, mini, shadow, digital, banner, simple, standard, thin, speed, star
- **Custom fill characters** -- use any character instead of `#`
- **5 border styles** -- single, double, rounded, star, hash
- **8 output formats** -- plain, python, js, shell, html, markdown, c, css
- **Compose mode** -- title + subtitle + border in one command
- **Preview mode** -- see text in all fonts at once
- **Zero dependencies** -- only click for CLI (self-contained font rendering)

## Installation

```bash
pip install banr
```

Or with [pipx](https://pypa.github.io/pipx/) (recommended for CLI tools):

```bash
pipx install banr
```

## Quick Start

```bash
# Render text with default font
banr render "HELLO"

# Use a specific font
banr render "HELLO" --font slant

# Custom fill character
banr render "HELLO" --fill "@"

# Python docstring format
banr render "MyApp v2.0" --output python

# Compose a banner with border
banr compose --title "MyApp" --subtitle "v1.0.0" --border double

# Preview all fonts
banr preview "HELLO"

# List available fonts
banr fonts

# List output formats
banr formats

# List border styles
banr borders
```

## Commands

| Command | Description |
|---------|-------------|
| `banr render TEXT` | Render text as ASCII art |
| `banr compose` | Compose banner with title, subtitle, border |
| `banr preview TEXT` | Preview text in all fonts |
| `banr fonts` | List available fonts |
| `banr formats` | List output formats |
| `banr borders` | List border styles |

### Render Options

| Option | Default | Description |
|--------|---------|-------------|
| `--font, -f` | `block` | Font name |
| `--fill, -c` | `#` | Custom fill character |
| `--output, -o` | `plain` | Output format |
| `--width, -w` | none | Max output width |

### Compose Options

| Option | Default | Description |
|--------|---------|-------------|
| `--title, -t` | required | Title text |
| `--subtitle, -s` | none | Subtitle text |
| `--font, -f` | `block` | Font name |
| `--fill, -c` | `#` | Custom fill character |
| `--border, -b` | none | Border style |
| `--padding, -p` | `2` | Border padding |

## Fonts

| Font | Height | Style |
|------|--------|-------|
| `block` | 6 | Heavy block letters |
| `slant` | 6 | Forward-slanting italic |
| `mini` | 3 | Compact small |
| `shadow` | 6 | 3D shadow effect |
| `digital` | 5 | 7-segment LCD display |
| `banner` | 7 | Wide stretched |
| `simple` | 5 | Clean readable |
| `standard` | 6 | Classic figlet-style |
| `thin` | 6 | Single-width thin |
| `speed` | 5 | Compact italic |
| `star` | 5 | Asterisk-based decorative |

## Output Formats

| Format | Wrapping |
|--------|----------|
| `plain` | Raw ASCII art |
| `python` | `# comment` prefix per line |
| `js` | `/* ... */` block comment |
| `shell` | `echo '...'` per line |
| `html` | `<pre>...</pre>` |
| `markdown` | `` ```...``` `` code block |
| `c` | `/* ... */` block comment |
| `css` | CSS comment |

## Examples

```bash
# Block letters with custom fill
$ banr render "CLI" --font block --fill "@"
  @@   @@@@@@  @@@@
 @  @  @      @
@    @ @@@@   @
@@@@@@ @      @@@@
@    @ @      @
@    @ @@@@@@ @@@@

# Compose with subtitle and double border
$ banr compose --title " MyApp " --subtitle "v1.0" --font mini --border double
###########################
##                       ##
##  ### #   ### # # ###  ##
##  #   # # #   ### # #  ##
##  ### ### ###  #  ###  ##
##                       ##
##        v1.0            ##
###########################

# Python output format
$ banr render "Hi" --font mini --output python
# ###
#  #
# ###
# # #

# Preview all fonts
$ banr preview "OK"
--- block ---
...
```

## Use as Library

```python
from banr.renderer import render
from banr.formatters import format_output
from banr.composer import compose

# Render text
art = render("HELLO", font="block", fill="@")

# Format output
formatted = format_output("HELLO", output="python", font="block")

# Compose banner
banner = compose("MyApp", subtitle="v1.0", font="mini", border="double")
```

## Development

```bash
git clone https://github.com/izag8216/banr.git
cd banr
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## License

MIT License - see [LICENSE](LICENSE) for details.
