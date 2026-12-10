"""The plugin loaded by Navigator's own loader: its formats registered, and F3 opening a document rendered."""

from __future__ import annotations

from conftest import PACKAGE, docx

from navkit.events import KeyEvent

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _p(text: str, style: str = "") -> str:
    style_xml = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    return f"<w:p>{style_xml}<w:r><w:t>{text}</w:t></w:r></w:p>"


def _viewer(app):
    from navigator.widgets.viewer.file_window import FileWindow

    window = app.shell.desktop.active_window
    return window.viewer if isinstance(window, FileWindow) else None


def test_it_registers_its_formats_and_f3_opens_a_docx_rendered(tmp_path):
    from navigator.lib.viewer import registry
    from navigator.widgets.viewer.file_viewer.markup_view import MarkupView

    files = tmp_path / "files"
    files.mkdir()
    (files / "report.docx").write_bytes(docx(_p("Quarterly report", "Heading1") + _p("All is well.")))
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, directory=files)
        seen: dict = {}

        def look(a):
            seen["formats"] = sorted(registry.MARKUP_FORMATS)
            seen["docx"] = MarkupView.format_by_name("report.docx")
            seen["epub"] = MarkupView.format_by_name("Book.EPUB")

        def rendered(a):
            viewer = _viewer(a)
            return viewer is not None and viewer.render_layout is not None

        def read(a):
            viewer = _viewer(a)
            seen["label"] = viewer.format_label()
            seen["rows"] = [row.text for row in viewer.render_layout.rows]

        run_app(app, [Until(lambda a: a.plugins.get("documents").state == "started"), look,
                      KeyEvent("end"), KeyEvent("f3"), IDLE, Until(rendered), read])
    assert seen["formats"] == ["plugin_documents_docx", "plugin_documents_epub", "plugin_documents_fb2",
                               "plugin_documents_ipynb", "plugin_documents_odf", "plugin_documents_pdf",
                               "plugin_documents_rst"]
    assert seen["docx"] == "plugin_documents_docx" and seen["epub"] == "plugin_documents_epub"
    assert seen["label"] == "Word"
    assert any("Quarterly report" in row for row in seen["rows"])
