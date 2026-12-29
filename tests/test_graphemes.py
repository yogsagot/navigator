"""How a terminal groups Indic vowel signs and conjuncts into cells
(navkit.graphemes), and measuring it at the start (Terminal.start)."""

from __future__ import annotations

import os
import select
import threading

import pytest

from navkit import graphemes
from navkit.bidi import clusters, display_width, fit_cells
from navkit.capabilities import TerminalInfo
from navkit.screen import ScreenBuffer, char_width
from navkit.terminal import Terminal


@pytest.fixture(autouse=True)
def _codepoints_after():
    yield
    graphemes.use(graphemes.CODEPOINTS)


def _cells(text: str) -> list[str]:
    return [cell for _, cell in clusters(text)]


# The widths measured with CSI 6 n in xfce4-terminal (VTE), kitty 0.32 and
# ghostty 1.4.
MEASURED = {
    graphemes.CODEPOINTS: {"का": 2, "क्ष": 2, "क्षा": 3, "डिस्क": 4, "নাম": 3, "กำ": 2},
    graphemes.MARKS: {"का": 1, "क्ष": 2, "क्षा": 2, "डिस्क": 3, "নাম": 2, "กำ": 2},
    graphemes.GRAPHEMES: {"का": 2, "क्ष": 2, "क्षा": 2, "डिस्क": 4, "নাম": 3, "กำ": 2},
}


@pytest.mark.parametrize("mode", graphemes.MODES)
def test_widths_are_the_terminals(mode):
    graphemes.use(mode)
    for text, width in MEASURED[mode].items():
        assert display_width(text) == width, text
    assert display_width(graphemes.PROBE) == {v: k for k, v in graphemes.PROBE_WIDTHS.items()}[mode]


def test_codepoints_give_a_vowel_sign_its_own_cell():
    assert _cells("डिस्क") == ["ड", "ि", "स्", "क"]


def test_marks_fold_a_vowel_sign_into_its_letter():
    graphemes.use(graphemes.MARKS)
    assert _cells("डिस्क") == ["डि", "स्", "क"]
    assert char_width("ि") == 0


def test_graphemes_join_a_conjunct_and_widen_it():
    graphemes.use(graphemes.GRAPHEMES)
    assert _cells("डिस्क क्षा") == ["डि", "स्क", " ", "क्षा"]
    assert [char_width(cell) for cell in _cells("डिस्क")] == [2, 2]
    # A virama with nothing after it joins nothing; a cluster of marks alone
    # stays one cell wide.
    assert _cells("क् ") == ["क्", " "]
    assert char_width("कं") == 1


def test_graphemes_keep_an_emoji_sequence_in_one_cell():
    graphemes.use(graphemes.GRAPHEMES)
    assert _cells("👨‍👩 🇱🇻") == ["👨‍👩", " ", "🇱🇻"]
    assert display_width("👨‍👩") == 2


def test_a_cut_never_splits_a_cluster():
    graphemes.use(graphemes.GRAPHEMES)
    assert fit_cells("डिस्क", 3) == "डि"
    graphemes.use(graphemes.MARKS)
    assert fit_cells("डिस्क", 1) == "डि"


def test_a_cluster_is_painted_as_one_wide_cell():
    graphemes.use(graphemes.GRAPHEMES)
    buffer = ScreenBuffer(6, 1)
    assert buffer.draw_text(0, 0, "डिस्क") == 4
    assert [buffer.get(x, 0)[0] for x in range(5)] == ["डि", "", "स्क", "", " "]


def test_the_guess_follows_the_environment():
    def guess(**env):
        return TerminalInfo.detect(is_tty=True, env={"TERM": "xterm-256color", **env})

    assert guess().clusters == graphemes.CODEPOINTS
    assert guess(TERM="xterm-ghostty").clusters == graphemes.GRAPHEMES
    assert guess(KITTY_WINDOW_ID="1").clusters == graphemes.MARKS
    assert guess().probe_clusters
    stated = guess(NAVKIT_CLUSTERS="marks")
    assert (stated.clusters, stated.probe_clusters) == (graphemes.MARKS, False)


@pytest.mark.parametrize(
    ("column", "mode"),
    [(6, graphemes.CODEPOINTS), (4, graphemes.MARKS), (5, graphemes.GRAPHEMES), (9, graphemes.CODEPOINTS)],
)
def test_start_measures_the_terminal(column, mode):
    """The answer to CSI 6 n decides; what is typed around it is kept."""
    master, slave = os.openpty()
    try:
        with os.fdopen(slave, "r", closefd=False) as tty_in, os.fdopen(slave, "w", closefd=False) as tty_out:
            info = TerminalInfo.detect(is_tty=True, env={"TERM": "xterm-256color", "LANG": "C.UTF-8"})
            terminal = Terminal(input_stream=tty_in, output_stream=tty_out, info=info)

            done = threading.Event()

            def answer():
                seen = b""
                while b"\x1b[6n" not in seen:
                    seen += os.read(master, 4096)
                os.write(master, b"a\x1b[2;" + str(column).encode() + b"Rb")
                # Go on reading what the terminal writes (stop()'s resets
                # included): macOS's pty holds about a kilobyte, and a write
                # into a full one waits for ever.
                while not done.is_set():
                    if select.select([master], [], [], 0.05)[0]:
                        os.read(master, 4096)

            thread = threading.Thread(target=answer, daemon=True)
            thread.start()
            terminal.start()
            try:
                assert graphemes.MODE == mode
                assert terminal.held_input
                assert terminal.read() == b"ab"
                assert not terminal.held_input
            finally:
                terminal.stop()
                done.set()
                thread.join(2)
    finally:
        os.close(master)
        os.close(slave)
