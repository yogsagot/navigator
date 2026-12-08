"""The plugin in Navigator: Enter goes inside an mbox, and F5 copies an attachment out."""

from __future__ import annotations

from conftest import PACKAGE, mbox, message

from navkit.events import KeyEvent

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


def test_enter_goes_inside_an_mbox_and_an_attachment_reads(tmp_path):
    files = tmp_path / "files"
    files.mkdir()
    mbox(files / "Inbox.mbox", [message("Invoice", attachments=[("invoice.pdf", b"%PDF-1.4 x", "application/pdf")])])
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)

        def on(name):
            def act(a):
                panel = a.shell.active_manager.active_panel
                names = [entry.name for entry in panel.items]
                panel.cursor = next(i for i, each in enumerate(names) if each.startswith(name))
            return act

        def inside(a):
            panel = a.shell.active_manager.active_panel
            return panel.location.outer is not None

        def in_message(a):
            panel = a.shell.active_manager.active_panel
            return any(entry.name == "invoice.pdf" for entry in panel.items)

        def read_it(a):
            from navigator.lib.drives import drive_of

            panel = a.shell.active_manager.active_panel
            entry = next(e for e in panel.items if e.name == "invoice.pdf")
            place = panel.entry_location(entry)
            with drive_of(place).open_read(place) as stream:
                seen["bytes"] = stream.read()
            seen["names"] = sorted(entry.name for entry in panel.items)

        run_app(app, [Until(lambda a: a.plugins.get("mail").state == "started"), LISTED, on("Inbox.mbox"),
                      KeyEvent("enter"), IDLE, Until(inside), LISTED, on("1 "), KeyEvent("enter"), IDLE,
                      Until(in_message), LISTED, read_it])
    assert seen["bytes"] == b"%PDF-1.4 x"
    assert seen["names"] == ["..", "invoice.pdf", "message.eml", "message.txt"]
