"""Tests for banr output formatters."""

import pytest

from banr.formatters import format_output, FORMATTERS


class TestFormatters:
    def test_plain_format(self):
        result = format_output("HI", output="plain", font="block")
        assert "#" in result
        assert "\n" in result

    def test_python_format(self):
        result = format_output("HI", output="python", font="block")
        for line in result.split("\n"):
            assert line.startswith("# ")

    def test_js_format(self):
        result = format_output("HI", output="js", font="block")
        assert result.startswith("/*")
        assert result.endswith("*/")
        assert " * " in result

    def test_shell_format(self):
        result = format_output("HI", output="shell", font="block")
        for line in result.split("\n"):
            assert line.startswith("echo '")

    def test_html_format(self):
        result = format_output("HI", output="html", font="block")
        assert "<pre>" in result
        assert "</pre>" in result

    def test_markdown_format(self):
        result = format_output("HI", output="markdown", font="block")
        assert result.startswith("```")
        assert result.endswith("```")

    def test_c_format(self):
        result = format_output("HI", output="c", font="block")
        assert result.startswith("/*")
        assert result.endswith("*/")

    def test_css_format(self):
        result = format_output("HI", output="css", font="block")
        assert "/*" in result
        assert "*/" in result

    def test_unknown_format_raises(self):
        with pytest.raises(ValueError, match="Unknown output format"):
            format_output("HI", output="nonexistent")

    def test_all_formatters_produce_output(self):
        for name in FORMATTERS:
            result = format_output("A", output=name, font="block")
            assert len(result) > 0, f"Formatter {name} produced empty output"

    def test_custom_fill_in_format(self):
        result = format_output("A", output="plain", font="block", fill="@")
        assert "@" in result
