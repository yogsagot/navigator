"""The plugin in Navigator: merge through its box with the order changed, and a guard plugin's refusal."""

from __future__ import annotations

from conftest import PACKAGE, pdf, widths

from navkit.events import KeyEvent
from navkit.hooks import HOOKS

from navigator.testing import IDLE, LISTED, Sandbox, Until, plugin_app, run_app


# A component's module is imported only once the plugin is registered (its markup half is joined to it
# then): the tests name the dialogs by their class names rather than importing them first.


def _run(command):
    def act(a):
        from navkit import commands

        a.shell.spawn(commands.run(a, command()))
    return act


def _tag_pdfs(a):
    panel = a.shell.active_manager.active_panel
    panel.marked = frozenset(e.name for e in panel.items if e.name.endswith(".pdf"))


def test_merge_with_the_order_changed_asks_and_tells_file_write(tmp_path):
    from navigator_plugin_pdftools.commands import MergePdfs

    files = tmp_path / "files"
    files.mkdir()
    pdf(files / "a.pdf", 1, first=1)
    pdf(files / "b.pdf", 1, first=2)
    asked, told = [], []
    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.write", lambda call: asked.append(call.data["path"]), phase="before")
        HOOKS.on("file.write", lambda call: told.append((call.data["path"], call.data["origin"])))
        app = plugin_app(PACKAGE, directory=files)

        def reorder(a):
            box = a.modal
            box.files.cursor = 1
            box.move(-1)  # b first
            box.target.value = "both"

        run_app(app, [Until(lambda a: a.plugins.get("pdftools").state == "started"), LISTED, _tag_pdfs,
                      _run(MergePdfs), Until(lambda a: type(a.modal).__name__ == "MergeDialog"), reorder,
                      KeyEvent("enter"), IDLE, Until(lambda a: told)])
    assert widths(files / "both.pdf") == [102, 101]
    assert asked == [files / "both.pdf"] and told == [(files / "both.pdf", "plugin_pdftools")]


def test_a_guard_refuses_and_nothing_is_written(tmp_path):
    from navigator_plugin_pdftools.commands import SplitPdf

    files = tmp_path / "files"
    files.mkdir()
    pdf(files / "doc.pdf", 2)
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        HOOKS.on("file.write", lambda call: call.veto("read-only today"), phase="before")
        app = plugin_app(PACKAGE, directory=files)

        def on_doc(a):
            panel = a.shell.active_manager.active_panel
            panel.cursor = [e.name for e in panel.items].index("doc.pdf")

        run_app(app, [Until(lambda a: a.plugins.get("pdftools").state == "started"), LISTED, on_doc,
                      _run(SplitPdf), Until(lambda a: a.modal is not None),
                      lambda a: seen.update(prompt=a.modal.prompt), KeyEvent("enter")])
    assert "read-only today" in seen["prompt"]
    assert sorted(p.name for p in files.iterdir()) == ["doc.pdf"]
