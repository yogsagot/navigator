"""navml's :class:`navml.coder.Coder`: the template shorthands pass their
arguments where the long forms take them, and return what those return."""

from __future__ import annotations

from navml.coder import Coder, CoderUtilities


def test_it_reads_a_template_with_the_given_line_ending(tmp_path):
    (tmp_path / "t.txt").write_text("a;b")
    c = Coder()
    c.it(str(tmp_path), "t.txt", eol=";")
    assert [line["code"] for line in c.code if line["code"]] == ["a", "b"]


def test_itb_returns_the_block_it_read(tmp_path):
    (tmp_path / "t.txt").write_text("one\ntwo\n")
    block = Coder().itb(str(tmp_path), "t.txt")
    assert isinstance(block, Coder)
    assert [line["code"] for line in block.code if line["code"]] == ["one", "two"]


def test_import_template_block_fills_in_the_context(tmp_path):
    (tmp_path / "t.txt").write_text("hello {{ name }}\n")
    block = Coder().import_template_block(str(tmp_path), "t.txt", context={"name": "world"})
    assert "hello world" in block.render()


def test_the_to_coder_shorthands_return_the_coder(tmp_path):
    (tmp_path / "p.py").write_text("x = 1\n")
    assert isinstance(CoderUtilities().ptc(str(tmp_path), "p.py"), Coder)
