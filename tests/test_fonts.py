"""Tests for banr font definitions."""

import pytest

from banr.fonts import FONTS, get_font, list_fonts


class TestFontRegistry:
    def test_all_fonts_loadable(self):
        for name in FONTS:
            font = get_font(name)
            assert "height" in font
            assert "chars" in font
            assert font["height"] >= 3

    def test_get_font_unknown(self):
        with pytest.raises(ValueError, match="Unknown font"):
            get_font("nonexistent")

    def test_get_font_case_insensitive(self):
        block = get_font("Block")
        block2 = get_font("BLOCK")
        block3 = get_font("block")
        assert block == block2 == block3

    def test_font_count(self):
        assert len(FONTS) >= 8

    def test_list_fonts(self):
        fonts = list_fonts()
        assert len(fonts) >= 8
        assert all("name" in f for f in fonts)
        assert all("height" in f for f in fonts)
        assert all("chars" in f for f in fonts)


class TestFontCharCoverage:
    @pytest.mark.parametrize("font_name", list(FONTS.keys()))
    def test_has_alphabet(self, font_name):
        font = get_font(font_name)
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            assert ch in font["chars"], f"Font {font_name} missing '{ch}'"

    @pytest.mark.parametrize("font_name", list(FONTS.keys()))
    def test_has_digits(self, font_name):
        font = get_font(font_name)
        for ch in "0123456789":
            assert ch in font["chars"], f"Font {font_name} missing '{ch}'"

    @pytest.mark.parametrize("font_name", list(FONTS.keys()))
    def test_has_space(self, font_name):
        font = get_font(font_name)
        assert " " in font["chars"], f"Font {font_name} missing space"

    @pytest.mark.parametrize("font_name", list(FONTS.keys()))
    def test_consistent_row_count(self, font_name):
        font = get_font(font_name)
        height = font["height"]
        for ch, rows in font["chars"].items():
            assert len(rows) == height, (
                f"Font {font_name} char '{ch}' has {len(rows)} rows, expected {height}"
            )

    @pytest.mark.parametrize("font_name", list(FONTS.keys()))
    def test_consistent_row_width(self, font_name):
        font = get_font(font_name)
        for ch, rows in font["chars"].items():
            widths = set(len(r) for r in rows)
            assert len(widths) == 1, (
                f"Font {font_name} char '{ch}' has inconsistent row widths: {widths}"
            )
