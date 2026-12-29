"""The plugin in Navigator: k8s:// in a panel, the link manager's live list and the remote shell's command."""

from __future__ import annotations

import sys
from pathlib import PurePosixPath

import pytest

from conftest import PACKAGE

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


# The fake kubectl runs the drive's commands here, and the drive speaks GNU's
# and toybox's stat -c, as inside a container; macOS's BSD stat has no -c.
needs_gnu_stat = pytest.mark.skipif(not sys.platform.startswith("linux"), reason="the fake kubectl needs GNU stat")


@needs_gnu_stat
def test_a_panel_goes_into_a_container_and_the_link_manager_lists_the_running_ones(cluster, tmp_path):
    from navigator.lib.drives import remote_shell, sessions
    from navigator.lib.drives.location import Location, Site
    from navigator.widgets.drives.link_manager import link_manager

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=tmp_path)

        def go(a):
            entry = sessions.link_entry("k8s")
            seen["entry"] = (entry.caption, entry.manager, entry.shell is not None)
            seen["live"] = [caption for caption, _ in link_manager.live_targets("k8s")]
            panel = a.shell.active_manager.active_panel
            target = Location(Site("k8s", "", "test-ctx"), PurePosixPath("/default/web-1/app"))
            seen["shell"] = remote_shell.command(target)
            a.shell.spawn(a.shell.go_remote(panel, target))

        def inside(a):
            panel = a.shell.active_manager.active_panel
            return panel.location.site.scheme == "k8s" and any(e.name == "etc" for e in panel.items)

        def look(a):
            seen["names"] = [e.name for e in a.shell.active_manager.active_panel.items]

        run_app(app, [Until(lambda a: a.plugins.get("k8s").state == "started"), go, IDLE, Until(inside), LISTED,
                      look])
    assert seen["entry"] == ("~K~ubernetes pod...", True, True)
    assert seen["live"] == ["default/web-1/app", "default/web-1/sidecar"]
    assert "exec -it web-1 -c app" in seen["shell"]
    assert seen["names"] == ["..", "etc", "srv"]
