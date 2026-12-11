"""mIRC's formatting codes as styled runs, URLs as links."""

from __future__ import annotations

from navigator_plugin_irc.formatting import (BOLD, COLOUR, HEX, ITALIC, RESET, REVERSE, UNDERLINE, Span, colour_hex,
                                             links, spans, strip, typed)


def test_plain_text_is_one_plain_span():
    assert spans("hello") == [Span("hello")]
    assert spans("") == []


def test_bold_italic_underline_toggle():
    assert spans(f"a {BOLD}b{BOLD} c") == [Span("a "), Span("b", bold=True), Span(" c")]
    assert spans(f"{ITALIC}{UNDERLINE}x") == [Span("x", italic=True, underline=True)]


def test_reset_ends_everything():
    assert spans(f"{BOLD}{COLOUR}4a{RESET}b") == [Span("a", bold=True, fg=4), Span("b")]


def test_colour_with_and_without_background():
    assert spans(f"{COLOUR}4red{COLOUR}04,12on blue{COLOUR}plain") == [
        Span("red", fg=4), Span("on blue", fg=4, bg=12), Span("plain")]


def test_a_colour_keeps_the_background_it_does_not_name():
    assert spans(f"{COLOUR}2,8a{COLOUR}3b") == [Span("a", fg=2, bg=8), Span("b", fg=3, bg=8)]


def test_three_digits_are_two_and_a_digit_of_text():
    assert spans(f"{COLOUR}123") == [Span("3", fg=12)]


def test_a_comma_without_a_digit_is_text():
    assert spans(f"{COLOUR}4,hi") == [Span(",hi", fg=4)]


def test_colour_99_is_the_default():
    assert spans(f"{COLOUR}99,99x") == [Span("x")]


def test_hex_colours():
    assert spans(f"{HEX}FF8000orange{HEX}00ff00,000000g{HEX}x") == [
        Span("orange", fg="#ff8000"), Span("g", fg="#00ff00", bg="#000000"), Span("x")]


def test_reverse_is_carried():
    assert spans(f"{REVERSE}r") == [Span("r", reverse=True)]


def test_colour_hex_looks_up_the_table():
    assert colour_hex(4) == "#ff0000" and colour_hex(98) == "#ffffff" and colour_hex("#123456") == "#123456"
    assert colour_hex(None) is None and colour_hex(120) is None


def test_strip_leaves_the_plain_text():
    assert strip(f"{BOLD}a{COLOUR}4,5b{RESET}c{HEX}ffffffd") == "abcd"


def test_urls_are_links_without_the_sentence_round_them():
    assert links("see https://example.org/a_b?x=1. ok") == [(4, 31, "https://example.org/a_b?x=1")]
    assert links("(https://en.wikipedia.org/wiki/Foo_(bar))") == [
        (1, 40, "https://en.wikipedia.org/wiki/Foo_(bar)")]
    assert links("go to www.example.org, now") == [(6, 21, "https://www.example.org")]
    assert links("no links here") == []


def test_a_link_inside_formatting_splits_the_runs():
    found = spans(f"{BOLD}look: https://x.org/p{BOLD} done")
    assert found == [Span("look: ", bold=True), Span("https://x.org/p", bold=True, link="https://x.org/p"),
                     Span(" done")]


def test_typed_marks_become_codes():
    assert typed("%Bbold%B and %C4red%O and 100%%") == f"{BOLD}bold{BOLD} and {COLOUR}4red{RESET} and 100%"
    assert typed("50% off") == "50% off"
