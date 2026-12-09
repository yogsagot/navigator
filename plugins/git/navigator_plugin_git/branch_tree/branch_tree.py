"""The Log's branches: PyCharm's branches pane -- HEAD, Local, Remote, Tags.

A navml :class:`~navml.widgets.dialog.tree_view.TreeView` of
:class:`~navml.widgets.dialog.tree_view.TreeNode`; each branch's node carries
its :class:`~navigator_plugin_git.repo.Branch` as ``data``, the group nodes
none.  The top node, *All branches*, stands for ``--all``.  Remote branches
are grouped by remote (``origin``), as PyCharm groups them.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navml.widgets.dialog.tree_view import TreeNode, TreeView

from navigator_plugin_git.repo import Branch

#: ``data`` of the *All branches* node.
ALL = "--all"


def build(branches: list[Branch], head: str) -> TreeNode:
    """The tree for *branches*: *All branches*, the current one (*head*: its
    name, or a short sha when detached), then the groups, opened."""
    local = [TreeNode(("* " if branch.current else "") + branch.name, data=branch)
             for branch in branches if branch.kind == "local"]
    remotes: dict[str, list[TreeNode]] = {}
    for branch in branches:
        if branch.kind == "remote":
            remote, _, name = branch.name.partition("/")
            remotes.setdefault(remote, []).append(TreeNode(name, data=branch))
    tags = [TreeNode(branch.name, data=branch) for branch in branches if branch.kind == "tag"]
    groups = [TreeNode(tr("HEAD ({branch})").format(branch=head), data="HEAD")]
    if local:
        groups.append(TreeNode(tr("Local"), local, expanded=True))
    if remotes:
        groups.append(TreeNode(tr("Remotes"), [TreeNode(remote, nodes, expanded=True)
                                              for remote, nodes in sorted(remotes.items())], expanded=True))
    if tags:
        groups.append(TreeNode(tr("Tags"), tags, expanded=False))
    return TreeNode(tr("All branches"), groups, data=ALL, expanded=True)


class BranchTree(TreeView):
    """The refs the Log can show; Enter (or the cursor) picks one."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        # Typing goes to the commit list's filter, not to a search of the refs.
        self.type_to_search = False

    @property
    def chosen_ref(self) -> Any:
        """What the node under the cursor stands for: ``--all``, ``HEAD``, a
        :class:`Branch`, or None for a group's title."""
        node = self.selected_node()
        return None if node is None else node.data


__all__ = ["ALL", "BranchTree", "build"]
