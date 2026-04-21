"""Tests for banr renderer."""

import pytest

from banr.renderer import measure, render


class TestRender:
    def test_basic_render(self):
        result = render("A", font="block")
        assert isinstance(result, str)
        assert len(result) > 0
        lines = result.split("\n")
        assert len(lines) == 6

    def test_empty_text(self):
        result = render("")
        assert result == ""

    def test_multi_char(self):
        result = render("AB", font="block")
        lines = result.split("\n")
        assert len(lines) == 6
        for line in lines:
            assert len(line) > 0

    def test_custom_fill(self):
        result = render("A", font="block", fill="@")
        assert "@" in result
        assert "#" not in result

    def test_unknown_char_uses_space(self):
        result = render("@", font="block")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_spaces_render(self):
        result = render("A B", font="block")
        assert "A" not in result
        lines = result.split("\n")
        assert len(lines) == 6

    def test_different_fonts(self):
        for font in ["block", "slant", "mini", "shadow", "digital", "banner", "simple", "standard", "thin", "speed", "star"]:
            result = render("HI", font=font)
            assert len(result) > 0, f"Font {font} produced empty output"
            lines = result.split("\n")
            assert len(lines) >= 3, f"Font {font} produced too few lines"

    def test_numbers(self):
        result = render("123", font="block")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_lowercase_converted(self):
        upper = render("ABC", font="block")
        lower = render("abc", font="block")
        assert upper == lower

    def test_fill_hash_kept(self):
        result = render("A", font="block", fill="#")
        assert "#" in result

    def test_fill_star(self):
        result = render("X", font="block", fill="*")
        assert "*" in result
        assert "#" not in result


class TestMeasure:
    def test_measure_basic(self):
        dims = measure("A", font="block")
        assert "width" in dims
        assert "height" in dims
        assert dims["height"] == 6
        assert dims["width"] > 0

    def test_measure_multi_char(self):
        d1 = measure("A", font="block")
        d2 = measure("AB", font="block")
        assert d2["width"] > d1["width"]

    def test_measure_different_fonts(self):
        block = measure("X", font="block")
        mini = measure("X", font="mini")
        assert block["height"] != mini["height"]
