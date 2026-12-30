"""Trees: the library's TreeView, and the directory tree a panel becomes."""

from __future__ import annotations

import asyncio
import pathlib

import pytest

from navkit.application import Application
from navkit.events import KeyEvent, MouseClickEvent
from navkit.screen import ScreenBuffer

from navml.widgets.dialog.tree_view import ChosenEvent, TreeNode, TreeView

from conftest import FakeTerminal, Until, run_app, settle, key_bar_hints


def node(name, *children, expanded=False):
    made = TreeNode(name, list(children))
    made.expanded = expanded
    return made


def sample():
    """``/`` with bin, usr (lib (x), share) and var; the root and usr open."""
    return node("/", node("bin"),
                node("usr", node("lib", node("x")), node("share"), expanded=True),
                node("var"), expanded=True)


#: Enough of a sheet that the cursor's style differs from a name's.
SHEET = "TreeView::node:selected { bg: red }"


def mounted_tree(root=None, width=30, height=10, cls=TreeView):
    from navkit.stylesheet import parse

    tree = cls()
    tree.root = root or sample()
    app = Application(tree, terminal=FakeTerminal(width, height),
                      stylesheet=parse(SHEET))
    tree.x = tree.y = 0
    tree.width, tree.height = width, height
    tree.focus()
    settle()
    return app, tree


def rows(tree):
    buffer = ScreenBuffer(tree.width, tree.height)
    tree.render_tree(buffer)
    # Without the frame's right edge, so a row reads as what the tree drew.
    return ["".join(buffer.get(x, y)[0] or " " for x in range(tree.width - 1)).rstrip()
            for y in range(tree.height)]


def names(tree):
    return [row.node.name for row in tree.items]


# -- drawing, as TTreeView.Draw does -----------------------------------------------------


def test_branches_rails_and_markers_are_drawn_as_the_original_draws_them():
    _, tree = mounted_tree()
    assert rows(tree)[1:7] == [
        "│  /",
        "│  ├───bin",
        "│  ├─[-] usr",
        "│  │  ├─[+] lib",
        "│  │  └───share",
        "│  └───var",
    ]


def test_the_expanded_view_draws_a_junction_instead_of_a_marker():
    _, tree = mounted_tree()
    tree.collapsible = False
    settle()
    assert "│  ├──┬usr" in rows(tree)
    assert "│  │  │  └───x" in rows(tree)       # everything is shown


def test_the_cursor_marks_the_name_one_column_early_and_nothing_else():
    app, tree = mounted_tree()
    tree.cursor = 1                      # bin
    settle()
    buffer = ScreenBuffer(tree.width, tree.height)
    tree.render_tree(buffer)
    selected = tree.part_style("node", selected=True)
    # " bin " begins on the last cell of "├───"
    assert [buffer.get(x, 2)[1] == selected for x in range(5, 12)] == [
        False, True, True, True, True, True, False]


# -- the node model and what the view does with it ------------------------------------------


def test_a_branch_opens_and_closes_and_the_cursor_follows_a_closed_one():
    _, tree = mounted_tree()
    lib = tree.root.children()[1].children()[0]
    tree.toggle(lib)
    settle()
    assert names(tree) == ["/", "bin", "usr", "lib", "x", "share", "var"]
    tree.cursor = 4                      # x
    settle()
    tree.toggle(tree.root.children()[1])  # close usr, around the cursor
    settle()
    assert names(tree) == ["/", "bin", "usr", "var"]
    assert tree.selected_node.name == "usr"


def test_children_are_read_only_when_a_branch_opens():
    calls = []

    def loader(parent):
        calls.append(parent.name)
        return [TreeNode("child")]

    root = TreeNode("/", loader=loader)
    root.expanded = True
    lazy = TreeNode("lazy", loader=loader, probe=lambda n: True)
    root.set_children([lazy])
    _, tree = mounted_tree(root)
    assert calls == []
    tree.toggle(lazy)
    settle()
    assert calls == ["lazy"] and names(tree) == ["/", "lazy", "child"]


def test_a_probe_answers_for_an_unopened_branch_and_an_empty_one_loses_its_marker():
    empty = TreeNode("empty", loader=lambda n: [])
    root = node("/", expanded=True)
    root.set_children([empty])
    _, tree = mounted_tree(root)
    assert "├───empty" not in "".join(rows(tree))   # unknown: assumed to have some
    tree.toggle(empty)
    settle()
    assert any(r.endswith("└───empty") for r in rows(tree))


def test_locate_opens_every_branch_above_the_node_it_finds():
    _, tree = mounted_tree()
    tree.root.children()[1].expanded = False
    tree.refresh()
    settle()
    found = tree.locate(["/", "usr", "lib", "x", "missing"])
    settle()
    assert found.name == "x" and tree.selected_node is found
    assert names(tree) == ["/", "bin", "usr", "lib", "x", "share", "var"]


# -- keys and the mouse ---------------------------------------------------------------------


def press(app, tree, *keys):
    for key in keys:
        asyncio.run(tree.dispatch_key(key))
        settle()


def test_right_opens_the_branch_and_moves_to_its_first_child():
    app, tree = mounted_tree()
    tree.cursor = 3                      # lib, closed
    settle()
    press(app, tree, KeyEvent("right"))
    assert tree.root.children()[1].children()[0].expanded is True
    assert tree.selected_node.name == "x"
    press(app, tree, KeyEvent("right"))  # x has no children: down a row
    assert tree.selected_node.name == "share"


@pytest.mark.parametrize("key", [KeyEvent("left"), KeyEvent("backspace")])
def test_left_and_backspace_move_to_the_parent(key):
    app, tree = mounted_tree()
    tree.cursor = 4                      # share
    settle()
    press(app, tree, key)
    assert tree.selected_node.name == "usr"
    press(app, tree, key)
    assert tree.selected_node.name == "/"
    press(app, tree, key)                # the root has no parent
    assert tree.selected_node.name == "/"


def test_backspace_closes_the_parent_and_left_does_not():
    app, tree = mounted_tree()
    usr = tree.root.children()[1]
    tree.cursor = 4                      # share
    settle()
    press(app, tree, KeyEvent("left"))
    assert tree.selected_node is usr and usr.expanded is True
    tree.cursor = 4
    settle()
    press(app, tree, KeyEvent("backspace"))
    assert tree.selected_node is usr and usr.expanded is False
    assert "share" not in names(tree)


@pytest.mark.parametrize("key", [KeyEvent("space", " "), KeyEvent("+", "+"), KeyEvent("-", "-")])
def test_space_plus_and_minus_toggle_the_branch_under_the_cursor(key):
    app, tree = mounted_tree()
    tree.cursor = 3                      # lib, closed
    settle()
    press(app, tree, key)
    assert tree.root.children()[1].children()[0].expanded is True


def test_star_opens_every_branch_already_read():
    app, tree = mounted_tree()
    tree.root.children()[1].children()[0].children()   # lib is read, not open
    press(app, tree, KeyEvent("*", "*"))
    assert "x" in names(tree)


def test_typing_searches_forward_and_backspace_and_escape_end_it():
    app, tree = mounted_tree()
    press(app, tree, KeyEvent("s", "s"))
    assert tree.selected_node.name == "share" and tree.search == "s"
    press(app, tree, KeyEvent("v", "v"))            # no "sv": stays put
    assert tree.selected_node.name == "share" and tree.search == "s"
    press(app, tree, KeyEvent("backspace"))
    assert tree.search == ""
    press(app, tree, KeyEvent("u", "u"), KeyEvent("escape"))
    assert tree.selected_node.name == "usr" and tree.search is None


# -- the quick search: a path, typed through the branches it opens -----------------------------


def counted():
    """``/`` with ``usr/local/bin``, ``usr/lib`` and ``var``, nothing read, and
    the paths whose children have been read, in order."""
    read = []

    def leaf(name):
        return TreeNode(name, loader=load, data=children.get(name, []))

    def load(parent):
        read.append(parent.name)
        return [leaf(name) for name in parent.data]

    children = {"usr": ["lib", "local"], "local": ["bin", "share"], "/": ["usr", "var"]}
    root = TreeNode("/", loader=load, data=children["/"], expanded=True)
    return root, read


def test_ctrl_s_starts_the_search_and_again_finds_the_next():
    app, tree = mounted_tree()
    press(app, tree, KeyEvent("s", ctrl=True))
    assert tree.search == "" and tree.selected_node.name == "/"
    press(app, tree, KeyEvent("*", "*"), KeyEvent("r", "r"))   # a wildcard, then r
    assert tree.selected_node.name == "usr" and tree.search == "*r"
    press(app, tree, KeyEvent("s", ctrl=True))                  # sha-r-e
    assert tree.selected_node.name == "share"
    press(app, tree, KeyEvent("s", ctrl=True))
    assert tree.selected_node.name == "var"
    press(app, tree, KeyEvent("s", ctrl=True))                  # wrapping round
    assert tree.selected_node.name == "usr"


def test_a_slash_opens_the_match_and_confines_the_search_to_its_children():
    root, read = counted()
    app, tree = mounted_tree(root)
    for char in "us/l":
        press(app, tree, KeyEvent(char, char))
    assert tree.selected_node.name == "lib" and tree.search_path == "us/l"
    press(app, tree, KeyEvent("o", "o"), KeyEvent("/", "/"), KeyEvent("b", "b"))
    assert tree.selected_node.names() == ["/", "usr", "local", "bin"]
    assert tree.search_path == "us/lo/b"
    # Only the branches the path went through were read.
    assert read == ["/", "usr", "local"]
    # "v" names var, but var is not inside local: refused.
    press(app, tree, KeyEvent("v", "v"))
    assert tree.selected_node.name == "bin" and tree.search == "b"


def test_backspace_climbs_back_out_through_a_slash():
    root, _ = counted()
    app, tree = mounted_tree(root)
    for char in "us/lo/":
        press(app, tree, KeyEvent(char, char))
    assert tree.selected_node.name == "bin"
    press(app, tree, KeyEvent("backspace"))
    assert tree.selected_node.name == "local" and tree.search_path == "us/lo"
    # "us/l", then "us/", then the slash itself: back out of usr, onto it.
    press(app, tree, KeyEvent("backspace"), KeyEvent("backspace"), KeyEvent("backspace"))
    assert tree.search_path == "us" and tree.search_scope is None
    assert tree.selected_node.name == "usr"
    press(app, tree, KeyEvent("backspace"), KeyEvent("backspace"), KeyEvent("v", "v"))
    assert tree.selected_node.name == "var"         # every row is in scope again


def test_a_slash_first_searches_from_the_root_and_a_leaf_takes_none():
    root, _ = counted()
    app, tree = mounted_tree(root)
    press(app, tree, KeyEvent("s", ctrl=True), KeyEvent("/", "/"))
    assert tree.search_scope is root and tree.selected_node.name == "usr"
    press(app, tree, KeyEvent("v", "v"), KeyEvent("/", "/"))    # var is empty
    assert tree.search_path == "/v" and tree.selected_node.name == "var"


def test_any_other_key_ends_the_search_and_does_its_job():
    app, tree = mounted_tree()
    press(app, tree, KeyEvent("b", "b"), KeyEvent("down"))
    assert tree.search is None and tree.selected_node.name == "usr"


def test_enter_ends_the_search_and_chooses_as_dns_did():
    seen = []

    class Chooser(TreeView):
        async def on_chosen(self, event):
            seen.append(event.node.name)
            return True

    app, tree = mounted_tree(cls=Chooser)
    press(app, tree, KeyEvent("v", "v"), KeyEvent("enter"))
    assert tree.search is None and seen == ["var"]


def test_without_type_to_search_typing_is_declined_and_ctrl_s_searches():
    app, tree = mounted_tree()
    tree.type_to_search = False
    assert asyncio.run(tree.dispatch_key(KeyEvent("v", "v"))) is False
    assert tree.search is None
    press(app, tree, KeyEvent("s", ctrl=True), KeyEvent("v", "v"))
    assert tree.selected_node.name == "var" and tree.edits_text


def test_the_footer_shows_the_path_typed_and_the_caret_follows_it():
    root, _ = counted()
    app, tree = mounted_tree(root)
    for char in "us/l":
        press(app, tree, KeyEvent(char, char))
    footer = rows(tree)[-1]
    assert " Search: us/l " in footer
    x, y = tree.cursor_position()
    assert y == tree.height - 1 and footer[x - len("us/l"):x] == "us/l"


def test_a_new_root_ends_the_search():
    app, tree = mounted_tree()
    press(app, tree, KeyEvent("v", "v"))
    tree.root = sample()
    settle()
    assert tree.search is None


def test_enter_emits_chosen_with_the_node():
    seen = []

    class Host(TreeView):
        async def on_chosen(self, event):
            seen.append(event.node.name)
            return True

    app, tree = mounted_tree(cls=Host)
    tree.cursor = 1
    settle()
    press(app, tree, KeyEvent("enter"))
    assert seen == ["bin"]


def test_a_click_on_a_marker_opens_the_branch():
    app, tree = mounted_tree()
    # lib is row 4 of the widget; its "[+]" is DOS Navigator columns 6-8.
    asyncio.run(tree.dispatch_mouse(MouseClickEvent(1 + 6, 4, "left")))
    settle()
    assert tree.root.children()[1].children()[0].expanded is True


# -- the directory tree in the file manager ---------------------------------------------------


@pytest.fixture
def places(tmp_path):
    for sub in ("alpha/inner", "beta", "gamma"):
        (tmp_path / sub).mkdir(parents=True)
    (tmp_path / "alpha" / "file.txt").write_text("hello")
    return tmp_path


def test_the_info_band_counts_the_files_with_their_bytes(places):
    from navigator.widgets.tree.directory_tree.directory_tree import count_files, files_line

    assert count_files(places / "alpha") == (1, 5)
    assert files_line(1, 5) == "1 file with 5 bytes"
    assert files_line(3, 1) == "3 files with 1 byte"
    assert files_line(2, 12345) == "2 files with 12,345 bytes"


def branch_in(a) -> bool:
    """The focused tree's branch at the cursor read: ``+`` opens it on a thread."""
    node = getattr(a.focused, "selected_node", None)
    return node is not None and node.loaded


def tree_on(places):
    """Ctrl+T, and the tree's cursor landed on the panel's directory -- its
    walk down is on a thread."""
    return [KeyEvent("t", ctrl=True),
            Until(lambda a: a.manager.tree.visible and a.manager.tree.selected_path == places.resolve(),
                  timeout=5)]


def test_ctrl_t_puts_a_tree_where_the_passive_panel_was(places):
    from test_nav import navigator

    app = navigator(places)
    seen = []
    run_app(app, [KeyEvent("t", ctrl=True),
                  Until(lambda a: a.manager.tree.selected_path == places.resolve(), timeout=5),
                  lambda a: seen.append((
        a.manager.left.visible, a.manager.right.visible, a.manager.tree.visible,
        a.manager.panels.children.index(a.manager.tree)
        < a.manager.panels.children.index(a.manager.right),
        a.focused is a.manager.left,
        a.manager.tree.selected_path,
    ))])
    assert seen == [(True, False, True, True, True, places.resolve())]


def test_ctrl_t_again_restores_the_panel(places):
    from test_nav import navigator

    app = navigator(places)
    run_app(app, [*tree_on(places), KeyEvent("tab"), KeyEvent("t", ctrl=True)])
    manager = app.manager
    assert (manager.right.visible, manager.tree.visible) == (True, False)
    assert manager.tree_replaces is None
    assert app.focused is manager.right      # the tree had it; the panel gets it


def test_the_tree_follows_the_active_panel(places):
    from test_nav import navigator

    app = navigator(places)
    seen = []
    run_app(app, [
        *tree_on(places),
        KeyEvent("down"), KeyEvent("enter"),          # the panel goes into alpha
        Until(lambda a: a.manager.tree.selected_path == (places / "alpha").resolve(), timeout=5),
        lambda a: seen.append(a.manager.tree.selected_path),
    ])
    assert seen == [(places / "alpha").resolve()]


def test_following_the_panel_resolves_nothing_on_the_loop(places, monkeypatch):
    import threading

    from test_nav import navigator

    app = navigator(places)
    on_loop = []
    real = pathlib.Path.resolve

    def resolve(self, *args, **kwargs):
        import traceback

        # The tree's following only: the panel's own Enter resolves too (B5's).
        callers = {frame.name for frame in traceback.extract_stack()}
        if (threading.current_thread() is threading.main_thread() and app.is_running
                and callers & {"_tree_follows_panel", "show_path", "show", "_walk_down"}):
            on_loop.append(self)
        return real(self, *args, **kwargs)

    run_app(app, [
        KeyEvent("t", ctrl=True),
        Until(lambda a: a.manager.tree.selected_path == places.resolve(), timeout=5),
        lambda a: monkeypatch.setattr(pathlib.Path, "resolve", resolve),
        KeyEvent("down"), KeyEvent("enter"),
        Until(lambda a: a.manager.tree.selected_path == (places / "alpha").resolve(), timeout=5),
        lambda a: monkeypatch.setattr(pathlib.Path, "resolve", real),
    ])
    assert [p for p in on_loop if "alpha" in str(p)] == []


def test_enter_in_the_tree_sends_the_panel_there_now(places):
    from test_nav import navigator

    app = navigator(places)
    # The tree opens the branches *above* the panel's directory, not its own:
    # "+" opens it, and Down reaches its first subdirectory.
    run_app(app, [
        *tree_on(places), KeyEvent("tab"),
        KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"), KeyEvent("enter"),
    ])
    assert app.manager.left.path == (places / "alpha").resolve()


def test_typing_in_the_ctrl_t_tree_goes_to_the_command_line(places):
    from test_nav import navigator

    app = navigator(places)
    run_app(app, [*tree_on(places), KeyEvent("tab"), KeyEvent("g", "g")])
    assert app.shell.command_line.value == "g"
    assert app.manager.tree.search is None


def test_ctrl_s_in_the_ctrl_t_tree_walks_a_path_and_enter_sends_the_panel(places):
    from test_nav import navigator

    app = navigator(places)
    # From the root, every directory down to alpha typed whole, "/" between.
    typed = "/" + "/".join(places.resolve().parts[1:]) + "/alpha"
    seen = []
    run_app(app, [
        *tree_on(places), KeyEvent("tab"), KeyEvent("s", ctrl=True),
        *[KeyEvent(char, char) for char in typed],
        lambda a: seen.append((a.manager.tree.search_path, a.manager.tree.edits_text)),
        KeyEvent("enter"),
    ])
    assert seen == [(typed, True)]
    # Enter ended the search and chose, as DN's did; the command line kept out.
    assert app.manager.left.path == (places / "alpha").resolve()
    assert app.shell.command_line.value == ""
    assert app.manager.tree.search is None


def test_a_cursor_at_rest_in_the_tree_takes_the_panel_with_it(places, monkeypatch):
    from test_nav import navigator
    from navigator.widgets.manager.manager import Manager

    monkeypatch.setattr(Manager, "LOCATE_DELAY", 0.01)
    app = navigator(places)
    alpha = (places / "alpha").resolve()
    # The panel follows after LOCATE_DELAY, from a timer: waited for, never a bare
    # step (CI's arm64 Mac had not got there yet, 2026-12-30).
    run_app(app, [
        *tree_on(places), KeyEvent("tab"), KeyEvent("+", "+"),
        KeyEvent("down"), Until(lambda a: a.manager.left.path == alpha, timeout=5),
    ], settle=0.1)
    assert app.manager.left.path == alpha


def test_the_menu_entry_is_ctrl_t_and_is_enabled(places):
    from test_nav import navigator, _entry
    from navml.widgets.menu.menu_box.menu_box import key_caption

    app = navigator(places)
    seen = []

    def look(a):
        item = _entry(a.shell.menu, "Panel", "Other panel", "Directory tree")
        seen.append((key_caption(item, a, a.manager.left),
                     a.command_enabled(item.command, a.manager.left)))

    run_app(app, [look])
    assert seen == [("Ctrl-T", True)]


# -- Choose Directory (Alt+T) --------------------------------------------------------------


def test_a_list_without_its_frame_gives_the_frame_cells_to_its_rows():
    _, tree = mounted_tree()
    tree.framed = False
    settle()
    assert (tree.inset, tree.inner_width, tree.rows) == (0, tree.width - 1, tree.height)
    assert rows(tree)[0] == "  /"          # the root at DOS Navigator's column 2
    assert tree.bar.x == tree.width - 1 and tree.bar.y == 0


def test_the_dialog_is_laid_out_as_ttreedialog_lays_it_out(places):
    from navigator.widgets.tree.change_dir_dialog import ChangeDirDialog
    from navml.widgets.dialog.control.control import parse_shortcut

    dialog = ChangeDirDialog(start=places)
    assert (dialog.modal_width, dialog.modal_height, dialog.title) == (49, 17, "Choose Directory")
    tree = dialog.tree
    assert (tree.framed, tree.x, tree.y, tree.width, tree.height) == (False, 1, 1, 31, 14)
    buttons = dialog.buttons_row
    assert [parse_shortcut(b.text)[0] for b in buttons] == [
        "OK", "Drive...", "Re-read", "MkDir", "Cancel"]
    # Fourteen wide, not the original's eleven: room for a translated *Re-read*.
    assert [(b.x, b.y, b.width) for b in buttons] == [(33, y, 14) for y in (2, 5, 8, 11, 14)]
    assert dialog.pick.default and dialog.drive.disabled
    assert dialog.row.visible is False     # Dialog's own bottom row is not this one's
    assert dialog.accept() == places.resolve()


@pytest.mark.parametrize("size, expected", [
    # The original's 49 by 17 is the floor ...
    ((80, 24), (60, 19)),
    # ... and the dialog grows with the screen, its tree with it; the buttons
    # stay in a compact column at the top, three rows apart.
    ((120, 40), (90, 32)),
])
def test_the_dialog_takes_its_size_from_the_screen(places, size, expected):
    from test_nav import navigator

    width, height = expected
    seen = []
    app = navigator(places, size=size)

    def look(a):
        d = a.modal
        seen.append((
            (d.width, d.height),
            (d.tree.x, d.tree.y, d.tree.width, d.tree.height),
            (d.where.y, d.where.width),
            [(b.x, b.y, b.width) for b in d.buttons_row],
        ))

    run_app(app, [KeyEvent("t", "t", alt=True), lambda a: None, look])
    assert seen == [(
        (width, height),
        (1, 1, width - 18, height - 3),
        (height - 2, width - 19),
        [(width - 16, 2 + i * 3, 14) for i in range(5)],

    )]


def chdir_run(places, *actions):
    from test_nav import navigator

    app = navigator(places)
    # The box's tree walks down to the panel's directory on a thread: wait
    # for the cursor to land before anything presses a key there.
    run_app(app, [KeyEvent("t", "t", alt=True),
                  Until(lambda a: getattr(a.modal, "accept", lambda: None)() == places.resolve(), timeout=5),
                  *actions, lambda a: None])
    return app


def test_alt_t_opens_it_on_the_active_panels_directory(places):
    seen = []
    chdir_run(places, lambda a: seen.append((type(a.modal).__name__, a.modal.accept(),
                                              a.focused is a.modal.tree)))
    assert seen == [("ChangeDirDialog", places.resolve(), True)]


def test_enter_in_the_tree_sends_the_panel_there(places):
    app = chdir_run(places, KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"), KeyEvent("enter"))
    assert app.modal is None
    assert app.manager.left.path == (places / "alpha").resolve()
    assert app.focused is app.manager.left


def test_ok_sends_the_panel_and_escape_leaves_it(places):
    app = chdir_run(places, KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"), KeyEvent("down"),
                    KeyEvent("down"), KeyEvent("k", "k", alt=True))
    assert app.manager.left.path == (places / "gamma").resolve()
    app = chdir_run(places, KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"), KeyEvent("escape"))
    assert app.modal is None and app.manager.left.path == places


def test_mkdir_makes_the_directory_where_the_tree_points(places):
    seen = []
    chdir_run(
        places,
        KeyEvent("+", "+"), Until(lambda a: a.modal.tree.selected_node.loaded, timeout=5),
        KeyEvent("down"),                                  # alpha
        KeyEvent("m", "m", alt=True), lambda a: None,      # MkDir, over the dialog
        KeyEvent("n", "n"), KeyEvent("e", "e"), KeyEvent("w", "w"),
        KeyEvent("enter"),
        Until(lambda a: type(a.modal).__name__ == "ChangeDirDialog"
              and a.modal.accept() == (places / "alpha" / "new").resolve(), timeout=5),
        lambda a: seen.append((type(a.modal).__name__, a.modal.accept())),
    )
    assert (places / "alpha" / "new").is_dir()
    assert seen == [("ChangeDirDialog", (places / "alpha" / "new").resolve())]


def test_mkdir_puts_the_panel_behind_on_the_directory_too(places):
    """The panel showing where *MkDir* made it looks again with its cursor on
    the new directory, as F7's does -- so Cancel leaves it there."""
    app = chdir_run(
        places,
        KeyEvent("m", "m", alt=True), lambda a: None,
        *[KeyEvent(c, c) for c in "new"], KeyEvent("enter"),
        Until(lambda a: type(a.modal).__name__ == "ChangeDirDialog"
              and a.modal.accept() == (places / "new").resolve(), timeout=5),
        Until(lambda a: a.manager.left.selected is not None and a.manager.left.selected.name == "new",
              timeout=5),
        KeyEvent("escape"),
    )
    assert app.modal is None
    assert app.manager.left.path == places
    assert app.manager.left.selected.name == "new"


def test_reread_keeps_the_cursor_and_finds_what_appeared(places):
    seen = []

    def appear(a):
        (places / "alpha" / "fresh").mkdir()

    chdir_run(
        places, KeyEvent("+", "+"), Until(lambda a: a.modal.tree.selected_node.loaded, timeout=5),
        KeyEvent("down"), appear,
        KeyEvent("r", "r", alt=True),
        Until(lambda a: a.modal.accept() == (places / "alpha").resolve(), timeout=5),
        lambda a: seen.append(a.modal.accept()),
        KeyEvent("+", "+"),
        Until(lambda a: a.modal.tree.selected_node.loaded, timeout=5),
        lambda a: seen.append([n.name for n in a.modal.tree.selected_node.children()]),
    )
    assert seen == [(places / "alpha").resolve(), ["fresh", "inner"]]


def test_the_menu_entry_is_alt_t_and_is_enabled(places):
    from test_nav import navigator, _entry
    from navml.widgets.menu.menu_box.menu_box import key_caption

    app = navigator(places)
    seen = []

    def look(a):
        item = _entry(a.shell.menu, "Panel", "Change directory")
        seen.append((key_caption(item, a, a.manager.left),
                     a.command_enabled(item.command, a.manager.left)))

    run_app(app, [look])
    assert seen == [("Alt-T", True)]


# -- the Directory Tree window (Disk > Directory tree) ---------------------------------------


def tree_window_run(places, *actions):
    from test_nav import navigator

    app = navigator(places)

    def open_it(a):
        from navigator.widgets.shell.commands import OpenTreeWindow

        a.spawn(a.run_command(OpenTreeWindow))

    def landed(a):
        window = a.shell.desktop.active_window
        tree = getattr(window, "tree", None)
        return tree is not None and tree.selected_path == places.resolve()

    run_app(app, [open_it, Until(landed, timeout=5), *actions, lambda a: None])
    return app


def test_the_window_opens_on_the_active_panels_directory_with_the_keys(places):
    from navigator.widgets.tree.tree_window import TreeWindow

    seen = []

    def look(a):
        window = a.shell.desktop.active_window
        tree = window.tree
        seen.append((type(window).__name__, window.title, tree.selected_path,
                     a.focused is tree,
                     (tree.framed, tree.x, tree.y, tree.width, tree.height)
                     == (False, 1, 1, window.width - 1, window.height - 2),
                     tree.x + tree.bar.x == window.width - 1))

    tree_window_run(places, look)
    assert seen == [("TreeWindow", "Directory Tree", places.resolve(), True, True, True)]


def test_enter_sends_the_file_managers_panel_and_keeps_the_keyboard(places):
    app = tree_window_run(places, KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"), KeyEvent("enter"))
    assert app.manager.left.path == (places / "alpha").resolve()
    window = app.shell.desktop.active_window
    assert type(window).__name__ == "TreeWindow" and app.focused is window.tree


def test_escape_closes_the_window(places):
    app = tree_window_run(places, KeyEvent("escape"))
    assert app.shell.desktop.active_window is app.manager



def test_closing_the_window_gives_the_keyboard_back_to_the_right_panel(places):
    from test_nav import navigator
    from navigator.widgets.shell.commands import OpenTreeWindow

    app = navigator(places)
    run_app(app, [KeyEvent("tab"), lambda a: a.spawn(a.run_command(OpenTreeWindow)),
                  lambda a: None, KeyEvent("escape"), lambda a: None])
    assert app.shell.desktop.active_window is app.manager
    assert app.focused is app.manager.right

def test_ctrl_r_rereads_the_windows_tree(places):
    seen = []
    tree_window_run(
        places, KeyEvent("+", "+"), Until(branch_in, timeout=5), KeyEvent("down"),
        lambda a: (places / "alpha" / "fresh").mkdir(),
        KeyEvent("r", ctrl=True),
        Until(lambda a: a.shell.desktop.active_window.tree.selected_path == (places / "alpha").resolve(),
              timeout=5),
        KeyEvent("+", "+"),
        Until(lambda a: a.shell.desktop.active_window.tree.selected_node.loaded, timeout=5),
        lambda a: seen.append(
            [n.name for n in a.shell.desktop.active_window.tree.selected_node.children()]),
    )
    assert seen == [["fresh", "inner"]]


def test_the_disk_menu_entry_is_enabled(places):
    from test_nav import navigator, _entry

    app = navigator(places)
    seen = []
    run_app(app, [lambda a: seen.append(a.command_enabled(
        _entry(a.shell.menu, "Disk", "Directory tree").command, a.manager.left))])
    assert seen == [True]


# -- dot-directories --------------------------------------------------------------


def _children_of(tree, path):
    node = tree.selected_node
    assert node.data == path.resolve()
    return [child.name for child in node.children()]


def test_a_directory_node_hides_dot_directories_when_asked(places):
    from navigator.widgets.tree.directory_tree.directory_tree import directory_node

    (places / ".secret").mkdir()
    assert ".secret" in [n.name for n in directory_node(places).children()]
    assert ".secret" not in [n.name for n in directory_node(places, hidden=False).children()]
    (places / "gamma" / ".only").mkdir()
    assert not directory_node(places / "gamma", hidden=False).has_children()


def test_show_path_grafts_the_dot_directory_it_goes_through(places):
    from navigator.widgets.tree.directory_tree.directory_tree import directory_root, show_path

    (places / ".config" / "app").mkdir(parents=True)
    (places / ".other").mkdir()
    _, tree = mounted_tree(directory_root(hidden=False))
    show_path(tree, places / ".config" / "app")
    assert tree.selected_node.data == (places / ".config" / "app").resolve()
    siblings = [n.name for n in tree.selected_node.parent.parent.children()]
    assert ".config" in siblings and ".other" not in siblings


def test_ctrl_h_hides_dot_directories_in_the_ctrl_t_tree(places):
    from test_nav import navigator

    (places / ".secret").mkdir()
    app = navigator(places)
    seen = []
    run_app(app, [
        *tree_on(places), KeyEvent("tab"), KeyEvent("+", "+"),
        Until(lambda a: a.manager.tree.selected_node.loaded, timeout=5),
        lambda a: seen.append(_children_of(a.manager.tree, places)),
        KeyEvent("h", ctrl=True),
        Until(lambda a: a.manager.tree.selected_path == places.resolve()
              and a.manager.tree.root.show_hidden is False, timeout=5),
        KeyEvent("+", "+"), Until(lambda a: a.manager.tree.selected_node.loaded, timeout=5),
        lambda a: seen.append(_children_of(a.manager.tree, places)),
    ])
    assert ".secret" in seen[0]
    assert ".secret" not in seen[1] and "alpha" in seen[1]


def test_a_tree_still_walking_back_down_does_not_take_the_panel_along(places, monkeypatch):
    """Ctrl+H re-reads the tree from ``/``; the cursor waits there until the
    walk back to the panel's directory lands.  A walk slower than the follow
    delay (a loaded machine, a slow mount on the way) must not send the panel
    to ``/``."""
    import threading
    import time

    from test_nav import navigator
    from navigator.widgets.manager.manager import Manager
    from navigator.widgets.tree.directory_tree import directory_tree as module

    monkeypatch.setattr(Manager, "LOCATE_DELAY", 0.01)
    gate, held = threading.Event(), threading.Event()
    real = module._walk_down

    def slow(root, place):
        if held.is_set():
            gate.wait(5)
        return real(root, place)

    monkeypatch.setattr(module, "_walk_down", slow)
    app = navigator(places)
    started = []
    seen = {}
    run_app(app, [
        *tree_on(places), KeyEvent("tab"),
        lambda a: held.set(),
        KeyEvent("h", ctrl=True),
        lambda a: started.append(time.monotonic()),
        # Many follow delays go by with the cursor resting on ``/``.
        Until(lambda a: time.monotonic() - started[0] > 0.3, timeout=5),
        lambda a: seen.update(waiting=a.manager.left.path),
        lambda a: gate.set(),
        Until(lambda a: a.manager.tree.selected_path == places.resolve(), timeout=5),
        lambda a: seen.update(landed=a.manager.left.path),
    ])
    assert seen["waiting"] == places.resolve()
    assert seen["landed"] == places.resolve()


def test_alt_t_and_the_tree_window_take_the_panels_setting(places):
    from test_nav import navigator
    from navigator.widgets.shell.commands import OpenTreeWindow

    (places / ".secret").mkdir()
    app = navigator(places)
    seen = []
    run_app(app, [
        KeyEvent("h", ctrl=True),
        KeyEvent("t", "t", alt=True), lambda a: None, KeyEvent("+", "+"),
        lambda a: seen.append(_children_of(a.modal.tree, places)),
        KeyEvent("escape"),
        lambda a: a.spawn(a.run_command(OpenTreeWindow)), lambda a: None, KeyEvent("+", "+"),
        lambda a: seen.append(_children_of(a.shell.desktop.active_window.tree, places)),
    ])
    assert seen == [["alpha", "beta", "gamma"]] * 2


# -- the quick search in the dialog and the window ------------------------------------------


def _walk_to_alpha(places):
    return [KeyEvent(char, char) for char in "/" + "/".join(places.resolve().parts[1:]) + "/alpha"]


@pytest.mark.parametrize("start", [[], [KeyEvent("s", ctrl=True)]])
def test_the_alt_t_tree_searches_by_typing_or_ctrl_s(places, start):
    seen = []
    chdir_run(places, *start, *_walk_to_alpha(places),
              lambda a: seen.append((a.modal.accept(), a.modal.tree.search is not None)),
              KeyEvent("escape"),
              lambda a: seen.append((a.modal is not None, a.modal.tree.search)))
    # Esc ended the search and left the dialog up.
    assert seen == [((places / "alpha").resolve(), True), (True, None)]


def test_the_tree_window_searches_and_enter_sends_the_panel(places):
    app = tree_window_run(places, *_walk_to_alpha(places), KeyEvent("enter"))
    assert app.manager.left.path == (places / "alpha").resolve()


def test_the_tree_window_shows_the_search_on_its_bottom_frame(places):
    seen = []

    def bottom(a):
        from navigator.widgets.tree.tree_window import TreeWindow

        window = a.focused
        while not isinstance(window, TreeWindow):
            window = window.parent
        # render_tree paints a widget where it stands in its parent.
        buffer = ScreenBuffer(window.x + window.width, window.y + window.height)
        window.render_tree(buffer)
        seen.append(("".join(buffer.get(window.x + x, window.y + window.height - 1)[0] or " "
                             for x in range(window.width)),
                     window.tree.cursor_position(), window.cursor_position(), window.height))

    tree_window_run(places, KeyEvent("s", ctrl=True), KeyEvent("/", "/"), bottom,
                    KeyEvent("escape"), bottom)
    row, tree_caret, window_caret, height = seen[0]
    assert " Search: / " in row
    # The caret is the window's, on the frame right after what was typed.
    assert tree_caret is None
    x, y = window_caret
    assert y == height - 1 and row[x - len(" Search: /"):x] == " Search: /"
    row, _, window_caret, _ = seen[1]
    assert "Search" not in row and window_caret is None   # Esc ended it


def test_the_tree_menu_joins_the_bar_and_a_right_click_offers_it_on_the_row_clicked(places):
    from navkit.events import MouseClickEvent
    from navml.widgets.dialog.control.control import parse_shortcut
    from navml.widgets.menu.menu_box.menu_box import key_caption
    from navml.widgets.menu.popup_menu import PopupMenu

    seen = {}

    def popup(a):
        return next((c for c in a.root.children if isinstance(c, PopupMenu)), None)

    def look(a):
        window = a.shell.desktop.active_window
        seen["bar"] = [parse_shortcut(e.text)[0] for e in a.shell.menu.entries()]
        seen["keys"] = [key_caption(e, a, a.focused) for e in window.tree_menu.entries()
                        if hasattr(e, "command")]

    def click_second_row(a):
        window = a.shell.desktop.active_window
        tree = window.tree
        seen["before"] = tree.cursor
        ox, oy = window.offset()
        y = tree.y + tree.inset + tree.header + 1
        a.post_event(MouseClickEvent(x=ox + window.x + tree.x + 3, y=oy + window.y + y,
                                     button="right", action="press"))

    def after(a):
        tree = a.shell.desktop.active_window.tree
        seen["cursor"] = tree.cursor - tree.scroll
        seen["items"] = [parse_shortcut(e.text)[0] for e in popup(a).box.entries() if hasattr(e, "command")]

    tree_window_run(places, look, click_second_row, Until(lambda a: popup(a) is not None), after,
                    KeyEvent("e", "e"), Until(lambda a: popup(a) is None),
                    lambda a: seen.update(search=a.shell.desktop.active_window.tree.search is not None))
    assert "Tree" in seen["bar"]
    assert seen["keys"] == ["Ctrl-R", "Ctrl-S", "Esc"]
    assert seen["cursor"] == 1
    assert seen["items"] == ["Re-read", "Quick search", "Close"]
    assert seen["search"]


def test_a_tree_s_search_names_ctrl_s_on_the_key_bar_and_its_label_stays_the_search(places):
    seen = {}

    def look(a):
        window = a.shell.desktop.active_window
        seen["label"] = window.tree.search_label()
        seen["hints"] = key_bar_hints(a)

    tree_window_run(places, KeyEvent("s", ctrl=True), KeyEvent("o", "o"), look)
    assert "Ctrl-S" not in seen["label"] and seen["label"].startswith(" Search: ")
    assert ("Ctrl+S", "Next") in seen["hints"]


def test_the_ctrl_t_tree_s_right_click_menu_goes_there_and_closes_it(places):
    from navkit.events import MouseClickEvent
    from navml.widgets.dialog.control.control import parse_shortcut
    from navml.widgets.menu.commands import ShowContextMenu
    from navml.widgets.menu.menu_box.menu_box import key_caption
    from navml.widgets.menu.menu_item import MenuItem
    from navml.widgets.menu.popup_menu import PopupMenu
    from test_nav import navigator

    app = navigator(places)
    seen = {}

    def popup(a):
        return next((c for c in a.root.children if isinstance(c, PopupMenu)), None)

    def right_click_elsewhere(a):
        # Any directory painted other than the cursor's: where the tree has
        # scrolled to depends on what else /tmp holds.
        tree = a.manager.tree
        index = next(i for i in range(tree.scroll, min(len(tree.items), tree.scroll + tree.rows))
                     if i != tree.cursor and isinstance(tree.items[i].node.data, pathlib.Path))
        seen["target"] = tree.items[index].node.data
        ox, oy = tree.offset()
        y = tree.inset + tree.header + index - tree.scroll
        a.post_event(MouseClickEvent(x=ox + tree.x + 4, y=oy + tree.y + y, button="right", action="press"))

    def look(a):
        tree = a.manager.tree
        seen["items"] = [(parse_shortcut(e.text)[0], key_caption(e, a, tree))
                         for e in popup(a).box.entries() if isinstance(e, MenuItem)]
        seen["at"] = tree.selected_path

    run_app(app, [
        KeyEvent("t", ctrl=True), Until(lambda a: a.manager.tree.visible and a.manager.tree.selected_path == places),
        right_click_elsewhere, Until(lambda a: popup(a) is not None), look,
        KeyEvent("g", "g"), Until(lambda a: popup(a) is None),
        Until(lambda a: a.manager.left.path == seen["target"]),
        lambda a: a.spawn(a.manager.tree.emit(ShowContextMenu())),
        Until(lambda a: popup(a) is not None), KeyEvent("c", "c"), Until(lambda a: popup(a) is None),
        lambda a: seen.update(tree=a.manager.tree.visible),
    ])
    assert seen["items"] == [("Go to directory", "Enter"), ("Re-read", "Alt-R"), ("Quick search", "Ctrl-S"),
                             ("Close tree", "Ctrl-T")]
    assert seen["at"] == seen["target"]  # the right click moved the cursor there first
    assert seen["tree"] is False


# -- tooltips -------------------------------------------------------------------


def test_a_tree_node_names_itself_whole_while_cut():
    long = "a-directory-with-a-long-name"
    deep = node("a", node("b", node("c", node("d", node(long), expanded=True), expanded=True), expanded=True),
                expanded=True)
    _app, tree = mounted_tree(node("/", node("bin"), deep, expanded=True), width=20)
    top = tree.inset + tree.header
    at = {row.node.name: i for i, row in enumerate(tree.items)}
    assert tree.shift == 0
    assert tree.tooltip_at(3, top + at["bin"]) == ""            # fits
    assert tree.tooltip_at(3, top + at[long]) == long          # runs past the right edge
    # The cursor on the deep name scrolls the rows sideways: shallow names lose their start.
    tree.cursor = at[long]
    settle()
    assert tree.shift > 0
    assert tree.tooltip_at(3, top + at["bin"] - tree.scroll) == "bin"


def test_a_directory_trees_node_gives_its_whole_path(tmp_path):
    from navigator.widgets.tree.directory_tree.directory_tree import DirectoryTree, directory_node

    (tmp_path / "one" / "two").mkdir(parents=True)
    root = directory_node(tmp_path)
    root.expanded = True
    _app, tree = mounted_tree(root, width=40, cls=DirectoryTree)
    top = tree.inset + tree.header
    at = next(i for i, row in enumerate(tree.items) if row.node.name == "one")
    assert tree.tooltip_at(3, top + at) == str(tmp_path / "one")


# -- a tree whose reads wait: nothing waits with them -------------------------------------------------


def stalled():
    """``/`` with ``usr`` (``lib``, ``local`` (``bin``)) and ``var``, read on
    threads; every read below ``/`` waits for the returned event, as one on a
    dead mount would, and the threads that read are recorded."""
    import threading

    gate = threading.Event()
    threads = []
    children = {"usr": ["lib", "local"], "local": ["bin"], "/": ["usr", "var"]}

    def leaf(name):
        return TreeNode(name, loader=load, probe=probe, data=children.get(name, []))

    def load(parent):
        threads.append(threading.current_thread())
        if parent.name != "/":
            gate.wait(5)
        return [leaf(name) for name in parent.data]

    def probe(node):
        threads.append(threading.current_thread())
        gate.wait(5)
        return bool(node.data)

    root = TreeNode("/", loader=load, data=children["/"], expanded=True)
    return root, gate, threads


def background_tree(root):
    app, tree = mounted_tree(root)
    tree.load_in_background = tree.probe_in_background = True
    return app, tree


def by_name(tree, name):
    return next(row.node for row in tree.items if row.node.name == name)


def test_space_on_a_branch_not_read_opens_it_without_waiting():
    import threading

    root, gate, threads = stalled()
    app, tree = background_tree(root)
    seen = {}

    def start(a):
        threads.clear()  # what the loop reads, not the setup before it
        tree.cursor = names(tree).index("usr")

    run_app(app, [
        start, KeyEvent(" ", " "),
        lambda a: seen.update(open=by_name(tree, "usr").expanded, rows=names(tree)),
        lambda a: gate.set(), Until(lambda a: "lib" in names(tree), timeout=5),
        # and until the new rows' probes are in: one still out when the app
        # stops is asked again on the main thread, the loop no longer running
        Until(lambda a: all(by_name(tree, name)._has_children is not None for name in ("lib", "local")),
              timeout=5),
    ])
    assert seen == {"open": True, "rows": ["/", "usr", "var"]}
    assert threading.main_thread() not in threads


def test_right_moves_into_a_branch_once_it_is_read():
    root, gate, _ = stalled()
    app, tree = background_tree(root)
    seen = {}
    run_app(app, [
        lambda a: setattr(tree, "cursor", names(tree).index("usr")), KeyEvent("right"),
        lambda a: seen.update(before=tree.selected_node.name),
        lambda a: gate.set(), Until(lambda a: tree.selected_node.name == "lib", timeout=5),
    ])
    assert seen["before"] == "usr"


def test_a_slash_confines_the_search_at_once_and_lands_once_the_branch_is_read():
    root, gate, _ = stalled()
    app, tree = background_tree(root)
    seen = {}
    run_app(app, [
        KeyEvent("u", "u"), KeyEvent("/", "/"),
        lambda a: seen.update(scope=tree.search_scope.name, on=tree.selected_node.name),
        lambda a: gate.set(), Until(lambda a: tree.selected_node.name == "lib", timeout=5),
        KeyEvent("l", "l"), KeyEvent("o", "o"),
        lambda a: seen.update(found=tree.selected_node.name, path=tree.search_path),
    ])
    assert seen == {"scope": "usr", "on": "usr", "found": "local", "path": "u/lo"}


def test_a_slash_into_a_branch_read_empty_is_taken_back():
    # var has no probe, so it is taken to have children until it is read.
    var = TreeNode("var", loader=lambda node: [])
    root = TreeNode("/", [TreeNode("usr", [TreeNode("lib")]), var], expanded=True)
    app, tree = background_tree(root)
    seen = {}
    run_app(app, [
        KeyEvent("v", "v"), KeyEvent("/", "/"),
        Until(lambda a: by_name(tree, "var").loaded, timeout=5),
        lambda a: seen.update(scope=tree.search_scope, path=tree.search_path, open=by_name(tree, "var").expanded),
    ])
    assert seen == {"scope": None, "path": "v", "open": False}


# -- the directory tree walks down off the loop --------------------------------------------------------


def test_showing_a_directory_walks_down_on_a_thread(tmp_path, monkeypatch):
    import threading

    from navigator.widgets.tree.directory_tree import directory_tree as module

    deep = tmp_path / "a" / "b" / "c"
    deep.mkdir(parents=True)
    threads = []
    real = module._subdirectories

    def recorded(node):
        threads.append(threading.current_thread())
        return real(node)

    monkeypatch.setattr(module, "_subdirectories", recorded)
    tree = module.DirectoryTree()
    app = Application(tree, terminal=FakeTerminal(40, 20))
    run_app(app, [
        lambda a: (threads.clear(), tree.show(deep)),
        Until(lambda a: tree.selected_path == deep.resolve(), timeout=5),
    ])
    assert threads and threading.main_thread() not in threads


def test_only_the_last_place_asked_for_moves_the_cursor(tmp_path, monkeypatch):
    import threading

    from navigator.widgets.tree.directory_tree import directory_tree as module

    first, second = tmp_path / "first", tmp_path / "second"
    first.mkdir()
    second.mkdir()
    gate = threading.Event()
    real = module._walk_down

    def slow_first(root, place):
        if place == first:
            gate.wait(5)  # lands after the second
        return real(root, place)

    monkeypatch.setattr(module, "_walk_down", slow_first)
    monkeypatch.setattr(module, "_PATHS", module.Background("test-tree-path", workers=2))
    tree = module.DirectoryTree()
    app = Application(tree, terminal=FakeTerminal(40, 20))
    seen = {}
    run_app(app, [
        lambda a: (tree.show(first), tree.show(second)),
        Until(lambda a: tree.selected_path == second.resolve(), timeout=5),
        lambda a: gate.set(),
        lambda a: seen.update(after=tree.selected_path),
    ])
    # The first walk landed too, late, and left the cursor where the second put it.
    assert seen["after"] == second.resolve()


def test_keys_typed_while_a_slash_waits_on_its_branch_are_played_after_it():
    root, gate, _ = stalled()
    app, tree = background_tree(root)
    seen = {}
    chosen = []

    async def on_chosen(event):
        chosen.append(event.node.name)
        return True

    tree.on_chosen = on_chosen
    run_app(app, [
        # "u", "/", then "lo" and Enter before usr's children are in.
        KeyEvent("u", "u"), KeyEvent("/", "/"), KeyEvent("l", "l"), KeyEvent("o", "o"), KeyEvent("enter"),
        lambda a: seen.update(before=(tree.selected_node.name, list(chosen))),
        lambda a: gate.set(), Until(lambda a: chosen, timeout=5),
    ])
    assert seen["before"] == ("usr", [])
    assert chosen == ["local"]
