"""Utilities > Git > Branches: PyCharm's branches popup.

A box of the branches -- the one checked out as its title, *New branch...*
and *Checkout tag or revision...* first, then the local branches and the
remote ones -- and, for the branch chosen, a second box of what can be done
to it: *Checkout*, *New branch from...*, *Merge into current*, *Rename...*
and *Delete* (local ones), as PyCharm's branch submenu has them.  A remote
branch's *Checkout* makes a local branch tracking it.

Each action runs on a thread under Navigator's progress box; git's refusal
-- a dirty work tree, an unmerged branch -- is said in its own words, and a
merge that stops on conflicts says so.  After any of them the panels and
the plugin's open windows read again.
"""

from __future__ import annotations

from typing import Any, Callable

from navkit.i18n import tr
from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu

from navigator_plugin_git.repo import Branch, GitError, Repository


async def _popup(app: Any, menu: SubMenu, title: str) -> Any:
    """*menu* in a box in the middle of the screen; the item chosen, or None."""
    behind = app.shell
    width, height = PopupMenu.measure(menu, app, behind, title)
    x = max(0, (app.root.width - width) // 2)
    y = max(1, (app.root.height - height) // 2)
    return await PopupMenu(menu, x, y, current=0, behind=behind, title=title).execute(app)


async def _ask_name(app: Any, title: str, caption: str, start: str = "") -> str:
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog

    answer = await EditLineDialog(start, history="plugin_git_branch", title=title, caption=caption).execute(app)
    return (answer or "").strip()


async def _run(app: Any, caption: str, work: Callable[[], Any]) -> Any:
    """*work* (blocking) on a thread under a progress box; :class:`GitError` passes through."""
    from navigator.lib.system.job import Job
    from navigator.lib.system.progress import run_with_progress
    from navigator.widgets.editor.loading import progress_box

    job = Job()
    job.position = job.total = 0
    # The box's Cancel only hides it: the work (a download, a git command) has no stop to check.
    job.cancellable = False
    return await run_with_progress(app, work, job, lambda: progress_box(job, caption))


async def _say(app: Any, text: str) -> None:
    await Dialog(title=tr("Git"), prompt=escape_caption(text), buttons="ok").execute(app)


def refresh_everything(app: Any) -> None:
    """After a branch changed: the panels and the plugin's own windows read again."""
    from navigator_plugin_git.commit_window import CommitWindow
    from navigator_plugin_git.log_window import LogWindow

    manager = getattr(app.shell, "active_manager", None)
    for window in list(app.shell.desktop.windows()):
        if isinstance(window, (LogWindow, CommitWindow)):
            window.reload()
    if manager is not None:
        for panel in (manager.left, manager.right):
            reload = getattr(panel, "reload", None)
            if reload is not None:
                reload()


async def show_branches(app: Any, repo: Repository) -> None:
    """The branches box, then the chosen branch's actions."""
    import asyncio

    try:
        branches, head = await asyncio.to_thread(lambda: (repo.branches(), repo.head_name()))
    except GitError as error:
        await _say(app, str(error))
        return
    menu = SubMenu()
    new_item = menu.add_item(tr("~N~ew branch..."))
    revision_item = menu.add_item(tr("Checkout ~t~ag or revision..."))
    chosen_branch: dict[int, Branch] = {}
    for kind, heading in (("local", tr("Local branches")), ("remote", tr("Remote branches"))):
        members = [branch for branch in branches if branch.kind == kind]
        if not members:
            continue
        menu.add_line()
        menu.add_item(heading).disabled = True
        for branch in members:
            caption = escape_caption(("* " if branch.current else "  ") + branch.name)
            if branch.track:
                caption += escape_caption(f"  [{branch.track}]")
            chosen_branch[id(menu.add_item(caption))] = branch
    chosen = await _popup(app, menu, tr("Branches: {head}").format(head=head or tr("no commit yet")))
    if chosen is None:
        return
    if chosen is new_item:
        await new_branch(app, repo, "HEAD")
    elif chosen is revision_item:
        revision = await _ask_name(app, tr("Checkout tag or revision"), tr("~T~ag, branch or commit"))
        if revision:
            await _act(app, tr("Checking out {ref}").format(ref=revision), lambda: repo.checkout(revision))
    elif id(chosen) in chosen_branch:
        await branch_actions(app, repo, chosen_branch[id(chosen)])


async def branch_actions(app: Any, repo: Repository, branch: Branch) -> None:
    """What can be done to *branch*: a box of actions, then the one chosen."""
    menu = SubMenu()
    actions: dict[int, str] = {}

    def add(caption: str, action: str) -> None:
        actions[id(menu.add_item(caption))] = action

    if not branch.current:
        add(tr("~C~heckout"), "checkout")
    add(tr("~N~ew branch from..."), "new")
    if not branch.current and branch.kind != "tag":
        add(tr("~M~erge into current"), "merge")
    if branch.kind == "local":
        add(tr("~R~ename..."), "rename")
        if not branch.current:
            add(tr("~D~elete"), "delete")
    chosen = await _popup(app, menu, branch.name)
    if chosen is None:
        return
    action = actions.get(id(chosen), "")
    if action == "checkout":
        if branch.kind == "remote":
            await _act(app, tr("Checking out {ref}").format(ref=branch.name), lambda: repo.checkout_remote(branch.name))
        else:
            target = branch.name if branch.kind == "local" else branch.ref
            await _act(app, tr("Checking out {ref}").format(ref=branch.name), lambda: repo.checkout(target))
    elif action == "new":
        await new_branch(app, repo, branch.ref)
    elif action == "merge":
        await merge(app, repo, branch)
    elif action == "rename":
        name = await _ask_name(app, tr("Rename branch"), tr("~N~ew name"), branch.name)
        if name and name != branch.name:
            if not await _valid(app, repo, name):
                return
            await _act(app, tr("Renaming {ref}").format(ref=branch.name), lambda: repo.rename_branch(branch.name, name))
    elif action == "delete":
        await delete(app, repo, branch)


async def _valid(app: Any, repo: Repository, name: str) -> bool:
    import asyncio

    if await asyncio.to_thread(repo.check_branch_name, name):
        return True
    await _say(app, tr("{name} is not a valid branch name").format(name=name))
    return False


async def _act(app: Any, caption: str, work: Callable[[], Any]) -> bool:
    """One action: run, refused in git's words, and everything read again after."""
    try:
        await _run(app, caption, work)
        return True
    except GitError as error:
        await _say(app, str(error))
        return False
    finally:
        refresh_everything(app)


async def new_branch(app: Any, repo: Repository, start: str) -> None:
    name = await _ask_name(app, tr("New branch"), tr("~N~ame"))
    if name and await _valid(app, repo, name):
        await _act(app, tr("Creating {ref}").format(ref=name), lambda: repo.create_branch(name, start))


async def merge(app: Any, repo: Repository, branch: Branch) -> None:
    try:
        clean = await _run(app, tr("Merging {ref}").format(ref=branch.name), lambda: repo.merge(branch.ref))
    except GitError as error:
        await _say(app, str(error))
        clean = True
    refresh_everything(app)
    if not clean:
        await _say(app, tr("Merging {ref} stopped on conflicts. Resolve them, stage the files and commit.")
                   .format(ref=branch.name))


async def delete(app: Any, repo: Repository, branch: Branch) -> None:
    if await Dialog(title=tr("Git"), prompt=tr("Delete the branch {name}?").format(name=escape_caption(branch.name)),
                    buttons="yes-no").execute(app) is not True:
        return
    try:
        await _run(app, tr("Deleting {ref}").format(ref=branch.name), lambda: repo.delete_branch(branch.name))
    except GitError as error:
        if "not fully merged" not in str(error):
            await _say(app, str(error))
            refresh_everything(app)
            return
        prompt = tr("{name} is not merged: its commits would be lost. Delete it anyway?")
        if await Dialog(title=tr("Git"), prompt=prompt.format(name=escape_caption(branch.name)),
                        buttons="yes-no").execute(app) is True:
            await _act(app, tr("Deleting {ref}").format(ref=branch.name),
                       lambda: repo.delete_branch(branch.name, force=True))
            return
    refresh_everything(app)


__all__ = ["branch_actions", "refresh_everything", "show_branches"]
