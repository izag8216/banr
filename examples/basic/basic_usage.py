"""Basic banr usage example."""

from banr.renderer import render
from banr.composer import compose
from banr.formatters import format_output

# Simple render
print(render("HELLO", font="block"))
print()

# Custom fill
print(render("WORLD", font="slant", fill="@"))
print()

# Compose with border
print(compose(" MyApp ", subtitle="v1.0", font="mini", border="double"))
print()

# Python format
print(format_output("CLI", font="mini", output="python"))
