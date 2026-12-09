"""``[plugin_git]`` in ``navigator.ini``: the git plugin's own settings."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting


class GitData(Section):
    """What the Log reads and how it shows it, and whether the panels show git's status."""

    name = "plugin_git"
    title = "Git"

    log_limit: int = Setting(1000, doc="How many commits the Log reads at a time")
    show_graph: bool = Setting(True, doc="Draw the commit graph beside the subjects")
    all_branches: bool = Setting(True, doc="The Log opens on every branch, not only the one checked out")
    #: Navigator's ``[file_manager] git_status`` until git left Navigator for this plugin (2026-12-09).
    panel_status: bool = Setting(
        True, doc="In a git work tree, each file's status and the branch in the panel title",
    )


def settings() -> GitData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_git``."""
    return cast(GitData, getattr(SETTINGS, GitData.name))
