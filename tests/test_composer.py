"""Tests for banr composer."""

import pytest

from banr.composer import compose, list_borders, BORDER_CHARS


class TestCompose:
    def test_basic_compose(self):
        result = compose("HI", font="block")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_with_subtitle(self):
        result = compose("HI", subtitle="hello world", font="block")
        assert "hello world" in result

    def test_single_border(self):
        result = compose("HI", font="block", border="single")
        lines = result.split("\n")
        assert lines[0].startswith("+")
        assert lines[0].endswith("+")
        assert lines[-1].startswith("+")
        assert lines[-1].endswith("+")
        for line in lines[1:-1]:
            assert line.startswith("|")
            assert line.endswith("|")

    def test_double_border(self):
        result = compose("HI", font="block", border="double")
        lines = result.split("\n")
        assert lines[0].startswith("#")
        assert lines[-1].endswith("#")

    def test_star_border(self):
        result = compose("HI", font="block", border="star")
        lines = result.split("\n")
        assert lines[0].startswith("*")
        assert lines[-1].endswith("*")

    def test_no_border(self):
        result = compose("HI", font="block", border=None)
        lines = result.split("\n")
        border_result = compose("HI", font="block", border="single")
        border_lines = border_result.split("\n")
        assert not lines[0].startswith("+")
        assert not lines[0].startswith("|")
        assert len(lines) < len(border_lines)

    def test_custom_fill(self):
        result = compose("A", font="block", fill="@")
        assert "@" in result

    def test_padding(self):
        r1 = compose("A", font="mini", border="single", padding=1)
        r2 = compose("A", font="mini", border="single", padding=3)
        w1 = len(r1.split("\n")[0])
        w2 = len(r2.split("\n")[0])
        assert w2 > w1


class TestListBorders:
    def test_returns_list(self):
        borders = list_borders()
        assert isinstance(borders, list)
        assert len(borders) >= 4

    def test_contains_standard_borders(self):
        borders = list_borders()
        assert "single" in borders
        assert "double" in borders
