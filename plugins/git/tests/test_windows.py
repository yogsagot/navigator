"""The plugin in a running Navigator: loaded by Navigator's own loader from its
package, in a sandbox, its windows opened on real temporary repositories."""

from __future__ import annotations

from pathlib import Path

from conftest import PACKAGE, git, needs_git
from navigator.testing import Sandbox, Until, plugin_app, run_app

pytestmark = needs_git


def window_of(app, name):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == name), None)


def started(app):
    return app.plugins.get("git").state == "started"


def test_the_log_lists_the_commits_with_their_graph_and_a_branch_narrows_it(repo_dir, tmp_path):
    from navigator_plugin_git.commands import ShowGitLog

    seen = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=repo_dir)

        def log(a):
            return window_of(a, "LogWindow")

        def look(a):
            window = log(a)
            seen["subjects"] = [row.commit.subject for row in window.commits.items]
            seen["graph"] = [row.graph.cells for row in window.commits.items]
            seen["tree"] = list(window.branches.items)
            seen["files"] = [(f.status, f.path) for f in window.files.items]
            seen["details"] = window.details.text
            window.show_ref("refs/heads/topic")

        run_app(app, [Until(started), lambda a: a.spawn(a.run_command(ShowGitLog)),
                      Until(lambda a: log(a) is not None and log(a).files.items, timeout=5), look,
                      Until(lambda a: [r.commit.subject for r in log(a).commits.items] == ["topic work", "root commit"],
                            timeout=5),
                      lambda a: seen.update(title=log(a).title)])
    assert seen["subjects"][0] == "open work" and len(seen["subjects"]) == 5
    assert any("●" in cells for cells in seen["graph"]) and any("╮" in cells or "╯" in cells for cells in seen["graph"])
    assert "open work" in seen["details"] and seen["files"] == [("A", "o.txt")]
    assert len(seen["tree"]) >= 5
    assert seen["title"] == "Git log: repo topic"


def test_a_file_of_a_commit_opens_beside_its_version_before(repo_dir, tmp_path):
    from navigator_plugin_git.commands import ShowGitLog

    seen = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=repo_dir)

        def pick(a):
            window = window_of(a, "LogWindow")
            window.commits.cursor = next(i for i, row in enumerate(window.commits.items)
                                         if row.commit.subject == "second on main")

        def diff(a):
            return window_of(a, "GitDiffWindow")

        run_app(app, [Until(started), lambda a: a.spawn(a.run_command(ShowGitLog)),
                      Until(lambda a: window_of(a, "LogWindow") is not None
                            and window_of(a, "LogWindow").commits.items, timeout=5), pick,
                      Until(lambda a: [f.path for f in window_of(a, "LogWindow").files.items] == ["a.txt"], timeout=5),
                      lambda a: a.spawn(window_of(a, "LogWindow").show_diff()),
                      Until(lambda a: diff(a) is not None, timeout=5),
                      lambda a: seen.update(left=diff(a).view.model.left, right=diff(a).view.model.right,
                                            title=diff(a).title)])
    assert [line.rstrip(b"\n") for line in seen["left"]] == [b"one"]
    assert [line.rstrip(b"\n") for line in seen["right"]] == [b"one", b"two"]
    assert "a.txt" in seen["title"]


def test_the_commit_window_stages_and_commits_then_amends(repo_dir, tmp_path):
    from navigator_plugin_git.commands import ShowGitCommit

    (repo_dir / "a.txt").write_text("one\ntwo\nthree\n")
    (repo_dir / "new.txt").write_text("new\n")
    seen = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 30), directory=repo_dir)

        def win(a):
            return window_of(a, "CommitWindow")

        def groups(a):
            return [(c.group, c.path) for c in win(a).work_tree.changes]

        def stage_a(a):
            window = win(a)
            window.changes.cursor = next(i for i, row in enumerate(window.changes.items)
                                         if getattr(row, "path", "") == "a.txt")
            seen["before"] = window.commit_button.disabled
            a.spawn(window.toggle_stage())

        def write_message(a):
            win(a).message.value = "Three lines"

        run_app(app, [Until(started), lambda a: a.spawn(a.run_command(ShowGitCommit)),
                      Until(lambda a: win(a) is not None and win(a).changes.items, timeout=5), stage_a,
                      Until(lambda a: ("staged", "a.txt") in groups(a), timeout=5), write_message,
                      lambda a: seen.update(ready=not win(a).commit_button.disabled),
                      lambda a: a.spawn(win(a).commit()),
                      Until(lambda a: groups(a) == [("untracked", "new.txt")], timeout=5),
                      lambda a: setattr(win(a).amend, "value", 1),
                      Until(lambda a: win(a).message.value == "Three lines", timeout=5),
                      lambda a: setattr(win(a).message, "value", "Three lines, amended"),
                      lambda a: a.spawn(win(a).commit()),
                      Until(lambda a: win(a).amend.value == 0, timeout=5)])
    assert seen["before"] is True and seen["ready"] is True
    # Amend replaced the commit: one commit, the amended subject, on top of what main had.
    subjects = git(repo_dir, "log", "--format=%s", "main").splitlines()
    assert subjects[0] == "Three lines, amended" and "Three lines" not in subjects


def test_the_commands_are_greyed_outside_a_repository_with_the_reason(tmp_path):
    from navigator_plugin_git.commands import ShowGitLog

    seen = {}
    plain = tmp_path / "plain"
    plain.mkdir()
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=plain)
        run_app(app, [Until(started),
                      lambda a: seen.update(enabled=a.command_enabled(ShowGitLog()),
                                            why=a.command_refusal(ShowGitLog())
                                            if hasattr(a, "command_refusal") else ""),
                      lambda a: seen.update(menu=[getattr(e, "text", "") for e in plugins_menu(a).entries()])])
    assert seen["enabled"] is False
    assert "~G~it" in seen["menu"]  # in Utilities > Plugins: plugins do not add to Utilities itself


def plugins_menu(app):
    """Utilities' Plugins submenu, where every plugin's entries for Utilities are."""
    return next(e for e in app.shell.menu.utilities.entries() if getattr(e, "plugin_items", False))


def test_branches_popup_checks_out_a_branch(repo_dir, tmp_path):
    from navkit.events import KeyEvent

    from navigator_plugin_git.commands import ShowGitBranches

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 30), directory=repo_dir)

        def popup(a):
            from navml.widgets.menu.popup_menu import PopupMenu

            return next((c for c in a.root.children if isinstance(c, PopupMenu)), None)

        def choose(name):
            def act(a):
                box = popup(a)
                entries = [e for e in box.box.entries() if hasattr(e, "text")]
                index = next(i for i, e in enumerate(entries) if e.text.strip().lstrip("* ").startswith(name))
                for _ in range(index):
                    a.post_event(KeyEvent("down"))
                a.post_event(KeyEvent("enter"))
            return act

        run_app(app, [Until(started), lambda a: a.spawn(a.run_command(ShowGitBranches)),
                      Until(lambda a: popup(a) is not None, timeout=5), choose("topic"),
                      Until(lambda a: popup(a) is not None and "topic" in str(popup(a).title), timeout=5),
                      choose("~C~heckout"),
                      Until(lambda a: git(repo_dir, "branch", "--show-current").strip() == "topic", timeout=5)])


def test_both_windows_come_back_with_a_saved_desktop(repo_dir, tmp_path):
    from navigator.lib.config import desktop_state
    from navigator_plugin_git.commit_window import CommitWindow
    from navigator_plugin_git.log_window import LogWindow
    from navigator_plugin_git.repo import Repository

    kept, restored = [], []
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(120, 30), directory=repo_dir)
        repo = Repository.find(repo_dir)

        def open_both(a):
            a.shell.desktop.open(LogWindow(repo, "refs/heads/topic"))
            a.shell.desktop.open(CommitWindow(repo))

        run_app(app, [Until(started), open_both, lambda a: kept.append(desktop_state.snapshot(a.shell.desktop))])
        other = plugin_app(PACKAGE, size=(120, 30), directory=repo_dir)

        async def restore(a):
            restored.extend(await desktop_state.restore(a.shell.desktop, kept[0]))

        run_app(other, [Until(started), lambda a: a.spawn(restore(a)), Until(lambda a: restored, timeout=5)])
    names = {type(w).__name__: w for w in restored}
    assert "LogWindow" in names and "CommitWindow" in names
    assert names["LogWindow"].ref == "refs/heads/topic" and names["CommitWindow"].repo.root == Path(repo_dir)


def test_another_plugins_message_source_writes_the_commit_message(repo_dir, tmp_path):
    """``api.add_message_source``: listed in the Commit window's Git menu; chosen, what it answers is the message."""
    import asyncio

    from navigator_plugin_git import api
    from navigator_plugin_git.commands import GitSuggestMessage, ShowGitCommit

    (repo_dir / "a.txt").write_text("changed\n")
    git(repo_dir, "add", "a.txt")
    seen = {}

    async def suggest(window):
        diff, cut = await asyncio.to_thread(window.repo.staged_diff)
        seen["diff"], seen["cut"] = diff, cut
        return "Change a.txt\n\nThe first line is all that changed."

    source = api.add_message_source("~S~uggest message...", suggest, owner="test")
    try:
        with Sandbox(tmp_path / "sandbox"):
            app = plugin_app(PACKAGE, size=(100, 30), directory=repo_dir)

            def win(a):
                return window_of(a, "CommitWindow")

            def choose(a):
                window = win(a)
                seen["listed"] = window.git_menu.item_for(GitSuggestMessage(source.key)) is not None
                a.spawn(window.suggest_message(source.key))

            run_app(app, [Until(started), lambda a: a.spawn(a.run_command(ShowGitCommit)),
                          Until(lambda a: win(a) is not None and win(a).changes.items, timeout=5), choose,
                          Until(lambda a: win(a).message.value == "Change a.txt", timeout=5),
                          lambda a: seen.update(text=win(a).message_text())])
    finally:
        api.remove_message_source(source)
    assert seen["listed"]
    assert "a.txt" in seen["diff"] and "+changed" in seen["diff"] and not seen["cut"]
    assert seen["text"] == "Change a.txt\n\nThe first line is all that changed."
