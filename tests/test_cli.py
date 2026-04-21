"""Tests for banr CLI."""

from click.testing import CliRunner

from banr.cli import cli


class TestCLI:
    def setup_method(self):
        self.runner = CliRunner()

    def test_render_command(self):
        result = self.runner.invoke(cli, ["render", "HELLO"])
        assert result.exit_code == 0
        assert len(result.output) > 0

    def test_render_with_font(self):
        result = self.runner.invoke(cli, ["render", "HI", "--font", "mini"])
        assert result.exit_code == 0
        assert len(result.output) > 0

    def test_render_with_fill(self):
        result = self.runner.invoke(cli, ["render", "A", "--fill", "@"])
        assert result.exit_code == 0
        assert "@" in result.output

    def test_render_with_output_format(self):
        result = self.runner.invoke(cli, ["render", "HI", "--output", "python"])
        assert result.exit_code == 0
        assert result.output.startswith("# ")

    def test_compose_command(self):
        result = self.runner.invoke(cli, ["compose", "--title", "HELLO"])
        assert result.exit_code == 0
        assert len(result.output) > 0

    def test_compose_with_subtitle(self):
        result = self.runner.invoke(cli, ["compose", "--title", "HI", "--subtitle", "v1.0"])
        assert result.exit_code == 0
        assert "v1.0" in result.output

    def test_compose_with_border(self):
        result = self.runner.invoke(cli, ["compose", "--title", "HI", "--border", "double"])
        assert result.exit_code == 0
        assert "#" in result.output

    def test_fonts_command(self):
        result = self.runner.invoke(cli, ["fonts"])
        assert result.exit_code == 0
        assert "block" in result.output
        assert "mini" in result.output

    def test_preview_command(self):
        result = self.runner.invoke(cli, ["preview", "HI"])
        assert result.exit_code == 0
        assert "block" in result.output

    def test_borders_command(self):
        result = self.runner.invoke(cli, ["borders"])
        assert result.exit_code == 0
        assert "single" in result.output

    def test_formats_command(self):
        result = self.runner.invoke(cli, ["formats"])
        assert result.exit_code == 0
        assert "python" in result.output
        assert "shell" in result.output

    def test_version(self):
        result = self.runner.invoke(cli, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
