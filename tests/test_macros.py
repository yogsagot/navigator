"""Macros: DOS Navigator's key macros (Ctrl+J R N records, Ctrl+J N plays,
anywhere) and its editor macros (``macros.ini``, Ctrl+J 0 in the editor) --
``navigator/lib/config/macros.py``."""

from __future__ import annotations

import pytest

from conftest import FakeTerminal, IDLE, Until, run_app
from navkit.events import KeyEvent, PasteEvent

from navigator.__main__ import Navigator
from navigator.lib.config import macros
from navigator.lib.config.macros import decode, encode, keys_of, parse, resolve, tokens


def ctrl(key: str) -> KeyEvent:
    return KeyEvent(key, ctrl=True)


def typed(text: str) -> list[KeyEvent]:
    return keys_of(text)


def record(slot: int) -> list[KeyEvent]:
    return [ctrl("j"), KeyEvent("r", "r"), KeyEvent(str(slot), str(slot))]


def play(slot: int) -> list[KeyEvent]:
    return [ctrl("j"), KeyEvent(str(slot), str(slot))]


# -- the model ---------------------------------------------------------------------


def test_keys_and_pastes_round_trip():
    events = [KeyEvent("a", "a"), KeyEvent("f7"), KeyEvent("x", ctrl=True, alt=True), PasteEvent("two\nlines")]
    assert decode(encode(events)) == events
    assert decode("not json") == [] and decode('[{"nothing": 1}, 3]') == []


def test_a_slot_is_kept_in_the_database():
    macros.store(3, [KeyEvent("a", "a")])
    macros.store(3, [KeyEvent("b", "b")])
    assert macros.load(3) == [KeyEvent("b", "b")]
    assert macros.load(4) == []


def test_text_is_typed_as_keys():
    assert [k.name for k in keys_of("aB\r\t")] == ["a", "shift+b", "enter", "tab"]


def test_dns_tokens():
    assert tokens("'it''s', 3") == ["it's", "3"]
    assert tokens("'a'^M'b'#65") == ["a\rbA"]
    assert tokens("WordLeft,2") == ["WordLeft", "2"]


MACROS = """\
; a comment
[*]
MACRO everywhere
  PRINT 'x'
ENDMACRO

[*.txt]
MACRO 1
  PRINT 'ab', 2
  GOTOXY 3, 0
  GOTOX 1
  GOTOY 2
  MARK 4
  GOTO 4
  WordLeft, 2
  word_right
  NoSuchThing
  PRINT
ENDMACRO
stray line
"""


def test_the_file_reads_as_dns_hgl_did():
    sections, problems = parse(MACROS)
    assert [s.masks for s in sections] == [["*"], ["*.txt"]]
    steps = sections[1].macros[0].steps
    assert [(s.kind, s.text, s.count, s.x, s.y) for s in steps] == [
        ("print", "ab", 2, None, None), ("goto", "", 1, 3, 0), ("goto", "", 1, 1, None),
        ("goto", "", 1, None, 2), ("mark", "", 4, None, None), ("jump", "", 4, None, None),
        ("command", "WordLeft", 2, None, None), ("command", "word_right", 1, None, None),
        ("command", "NoSuchThing", 1, None, None),
    ]
    assert len(problems) == 2 and "PRINT" in problems[0] and "stray line" in problems[1]
    found = macros.macros_for(sections, "notes.TXT")
    assert [m.name for m in found] == ["everywhere", "1"]
    assert [m.name for m in macros.macros_for(sections, "a.py")] == ["everywhere"]


def test_the_template_reads_without_a_problem():
    from navigator.lib.config import associations

    sections, problems = parse(associations.TEMPLATES[associations.MACROS])
    assert sections and not problems


def test_command_names_dns_and_navigators():
    from navigator.widgets.editor.commands import SwitchIndent

    entries = {"word_left": "WL", "page_up": "PU", "new_line": "NL", "text_start": "TS"}
    assert resolve("WordLeft", entries) == "WL"
    assert resolve("word_left", entries) == "WL"
    assert resolve("PgUp", entries) == "PU" and resolve("Enter", entries) == "NL"
    assert resolve("CtrlHome", entries) == "TS"
    assert resolve("SwitchIndent", entries) == SwitchIndent()
    assert resolve("NoSuchThing", entries) is None
    # DN's ``cmL*`` had names for macros alone (``MACRO.PAS``).
    from navigator.widgets.editor.commands import LCenter, LJustify, LLeft, LRight

    assert [resolve(name, entries) for name in ("LJustify", "LRight", "LLeft", "LCenter")] == [
        LJustify(), LRight(), LLeft(), LCenter()]
    # And ``cmInsertOn``/``cmInsertOff``/``cmIndentOn``/``cmIndentOff``, which set a mode
    # rather than flip it; ``SpecChar`` was DN's other name for the character table.
    from navigator.commands import AsciiTable
    from navigator.widgets.editor.commands import IndentOff, IndentOn, InsertOff, InsertOn

    assert [resolve(name, entries) for name in ("InsertOn", "InsertOff", "IndentOn", "IndentOff", "SpecChar")] == [
        InsertOn(), InsertOff(), IndentOn(), IndentOff(), AsciiTable()]


#: Every command name DN's editor macros took (``MACRO.PAS``, its ``Add`` lines).
DN_MACRO_NAMES = """
BlockEnd BlockPrint BlockRead BlockStart BlockWrite CalcBlock CapBlock CapString Center ContSearch
CopyBlock CtrlEnd CtrlHome DelBackChar DelChar DeltoEOLN DelWordLeft DelWordRight End Enter FCenter
FJustify FLeft FRight GotoLineNumber GoToMarker HideBlock IndentBlock IndentOff IndentOn InsertDate
InsertOff InsertOn InsertTime InsLine LCenter LJustify LLeft LoadText LowBlock LowString LRight
MarkLine MarkWord MoveBlock MoveBlockEnd MoveBlockStart MoveLeft MoveRight MoveUp PgDn PgUp
PlaceMarker Replace SaveTextAs SaveText ScrollDn ScrollUp SetMargins SortBlock SpecChar StartSearch
SwitchBack SwitchBlock SwitchFill SwitchHiColumn SwitchHighLight SwitchHiLine SwitchIndent
SwitchIns SwitchSave SwitchWrap Tab UnIndentBlock UpBlock UpString WordLeft WordRight
""".split()


def test_every_name_dns_macros_took_is_a_command_here_but_two_dn_never_ran():
    """``GoToMarker`` needs a marker number, which DN's macros never passed, and
    ``Center`` was declared (``COMMANDS.PAS``) but handled by nothing."""
    from navigator.lib.config.keybindings import TABLES, sections

    # What ``macros.editor_entries`` looks a name up among: the editor tables' names.
    wanted = {"editor", "edit_window"}
    entries = {entry.name: entry.binding
               for section in sections(Navigator, skip=[name for name, _, _ in TABLES if name not in wanted])
               if section.name in wanted for entry in section.entries}
    unresolved = [name for name in DN_MACRO_NAMES if resolve(name, entries) is None]
    assert unresolved == ["Center", "GoToMarker"]


# -- the recorder -------------------------------------------------------------------


@pytest.fixture
def files(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    (tmp_path / "zz.txt").write_text("one two three\nfour\nfive\n")
    return tmp_path


def navigator(path) -> Navigator:
    return Navigator(path, path, terminal=FakeTerminal(80, 24))


def test_keys_recorded_into_a_slot_play_again(files):
    app = navigator(files)
    seen = {}
    run_app(app, [
        *record(2),
        lambda a: seen.update(mark=a.shell.macro_mark.slot),
        *typed("echo hi"),
        *record(7),  # any slot stops it
        lambda a: seen.update(after=a.shell.macro_mark.slot, line=a.shell.command_line.value),
        lambda a: setattr(a.shell.command_line, "value", ""),
        *play(2), Until(lambda a: not a.macros.playing and a.shell.command_line.value == "echo hi"),
        lambda a: seen.update(played=a.shell.command_line.value),
    ])
    assert seen == {"mark": 2, "after": 0, "line": "echo hi", "played": "echo hi"}
    assert [k.char for k in macros.load(2)] == list("echo hi")
    assert macros.load(7) == []


def test_a_slot_survives_a_new_navigator(files):
    macros.store(1, keys_of("ls"))
    app = navigator(files)
    seen = {}
    run_app(app, [*play(1), Until(lambda a: not a.macros.playing and a.shell.command_line.value == "ls"),
                  lambda a: seen.update(line=a.shell.command_line.value)])
    assert seen["line"] == "ls"


def test_a_played_key_that_opens_a_dialog_has_it_take_the_next(files):
    from navml.widgets.dialog.dialog import Dialog

    macros.store(1, [KeyEvent("f7"), *keys_of("newdir")])
    app = navigator(files)
    seen = {}
    run_app(app, [*play(1), Until(lambda a: not a.macros.playing),
                  lambda a: seen.update(modal=isinstance(a.modal, Dialog),
                                        text=getattr(getattr(a.modal, "entry", None), "value", None)),
                  KeyEvent("escape"), IDLE])
    assert seen["modal"] and seen["text"] == "newdir"


def test_playing_while_recording_records_what_is_played(files):
    macros.store(1, keys_of("ab"))
    app = navigator(files)
    run_app(app, [*record(2), *play(1), Until(lambda a: not a.macros.playing), *typed("c"), *record(2)])
    assert [k.char for k in macros.load(2)] == ["a", "b", "c"]


# -- the editor ------------------------------------------------------------------------


def editor_window(app):
    from navigator.widgets.editor.edit_window import EditWindow

    window = app.shell.desktop.active_window
    return window if isinstance(window, EditWindow) else None


def test_a_macro_sets_overwrite_and_autoindent_whatever_they_were(files):
    """``InsertOff`` then a character overwrites; ``InsertOn`` puts insert back;
    ``IndentOff`` twice leaves autoindent off -- each a set, not a flip.  ``Y``
    is the macro's last step, so it is played out once ``Y`` is in the text."""
    from navigator.lib.config import associations

    path = associations.path_of(associations.MACROS)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("""\
[*.txt]
MACRO modes
  InsertOff
  PRINT 'X'
  InsertOn
  IndentOff
  IndentOff
  PRINT 'Y'
ENDMACRO
""")
    app = navigator(files)
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f4"), Until(lambda a: editor_window(a) is not None),
        ctrl("j"), KeyEvent("0", "0"), Until(lambda a: a.modal is not None),
        KeyEvent("enter"), Until(lambda a: a.modal is None and "Y" in editor_window(a).editor.document.encode().decode()),
        lambda a: seen.update(text=editor_window(a).editor.document.encode().decode(),
                              overwrite=editor_window(a).editor.overwrite,
                              indent=editor_window(a).editor.auto_indent),
    ], timeout=10)
    # X over the "o" of "one", Y inserted before "ne".
    assert seen["text"].startswith("XYne two three\n")
    assert seen["overwrite"] is False and seen["indent"] is False


def test_ctrl_j_0_offers_the_files_macros_and_plays_one(files):
    from navigator.lib.config import associations

    path = associations.path_of(associations.MACROS)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("""\
[*.txt]
MACRO stamp
  PRINT '>>'
  MARK 1
  CtrlEnd
  PRINT 'end'^M
  GOTO 1
  WordRight, 2
  PRINT '!'
ENDMACRO
""")
    app = navigator(files)
    seen = {}
    run_app(app, [
        KeyEvent("end"), KeyEvent("f4"), Until(lambda a: editor_window(a) is not None),
        ctrl("j"), KeyEvent("0", "0"), Until(lambda a: a.modal is not None),
        KeyEvent("enter"), Until(lambda a: a.modal is None and "!" in editor_window(a).editor.document.encode().decode()),
        lambda a: seen.update(text=editor_window(a).editor.document.encode().decode()),
    ], timeout=10)
    assert seen["text"] == ">>one two !three\nfour\nfive\nend\n"


def test_a_plugins_layer_adds_macros_and_loses_a_name_to_the_users(tmp_path, monkeypatch):
    from navigator.lib.config import associations

    monkeypatch.setattr(associations, "path_of", lambda name: tmp_path / name)
    (tmp_path / associations.MACROS).write_text("[*]\nMACRO mine\n  PRINT 'u'\nENDMACRO\n")
    associations.add_layer(associations.MACROS, "[*.txt]\nMACRO mine\n  PRINT 'p'\nENDMACRO\n"
                                                "MACRO theirs\n  PRINT 't'\nENDMACRO\n", "p")
    found = macros.macros_for(macros.read(), "a.txt")
    assert [(m.name, m.steps[0].text) for m in found] == [("mine", "u"), ("theirs", "t")]
    associations.remove_layers("p")
    assert [m.name for m in macros.macros_for(macros.read(), "a.txt")] == ["mine"]


def test_a_broken_layer_is_reported_and_the_rest_read(tmp_path, monkeypatch):
    from navigator.lib.config import associations
    from navigator.lib.system import errorlog
    from navkit.hooks import HOOKS

    reported = []
    monkeypatch.setattr(errorlog, "append", lambda error, context="": reported.append(context))
    HOOKS.error_sink = errorlog.append
    monkeypatch.setattr(associations, "path_of", lambda name: tmp_path / name)
    (tmp_path / associations.MACROS).write_text("")
    associations.add_layer(associations.MACROS, "stray\nMACRO ok\n  PRINT 'x'\nENDMACRO\n", "p")
    assert [m.name for m in macros.macros_for(macros.read(), "a.txt")] == ["ok"]
    assert reported and "macros.ini" in reported[0]
