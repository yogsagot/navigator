"""``nav plugin new`` and ``nav plugin check``, and ``navigator.testing``'s
sandbox: what a plugin's author starts from and checks with."""

from __future__ import annotations

import io
import os
import shutil
from pathlib import Path

import pytest

from navigator.lib.plugins import authoring, cli
from navigator.testing import Sandbox, Until, plugin_app, run_app


@pytest.fixture
def project(tmp_path) -> Path:
    return authoring.new("hello", tmp_path / "navigator-plugin-hello", name="Hello world")


def lines(report: authoring.Report) -> str:
    return "\n".join([*report.errors, *report.warnings, *report.passed])


def test_new_writes_a_project_that_checks_clean_and_starts(project, tmp_path):
    package = project / "navigator_plugin_hello"
    assert (package / "hello_dialog" / "hello_dialog_nml.py").is_file()  # built, as shipped
    assert (package / "hello_dialog" / "hello_dialog.pyi").is_file()
    report = authoring.check(project)
    assert report.ok, lines(report)
    assert any("no catalogue" in each for each in report.warnings)
    # What its own test does, here.
    seen = []

    def look(a):
        # In Utilities > Plugins, not on Utilities itself: item_for searches the submenus.
        item = a.shell.menu.utilities.item_for(app.plugins.get("hello").module.ShowHello)
        seen.append(item.text if item is not None else None)

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(package)
        run_app(app, [Until(lambda a: a.plugins.get("hello").state == "started"), look])
    assert seen == ["Hello world..."] and app.plugins.get("hello").state == "stopped"


def test_new_refuses_a_bad_id_and_a_taken_place(tmp_path):
    with pytest.raises(ValueError, match="not an id"):
        authoring.new("my_tool", tmp_path / "x")
    (tmp_path / "taken").mkdir()
    with pytest.raises(ValueError, match="there already"):
        authoring.new("tool", tmp_path / "taken")


def test_check_finds_what_would_keep_it_out(project):
    package = project / "navigator_plugin_hello"
    pyproject = project / "pyproject.toml"
    text = pyproject.read_text()
    pyproject.write_text(text.replace('hello = "navigator_plugin_hello:HelloPlugin"', "")
                         .replace("dependencies = []", 'dependencies = ["navigator-fm"]'))
    nml = package / "hello_dialog" / "hello_dialog.nml"
    nml.write_text(nml.read_text().replace("modal_width: 44", "modal_width: 50"))
    report = authoring.check(project)
    text = lines(report)
    assert not report.ok
    assert "no entry point hello" in text and "depends on navigator-fm" in text
    assert "markup:" in text and "python -m navml build navigator_plugin_hello" in text


def test_check_loads_it_and_says_why_it_would_not(project):
    init = project / "navigator_plugin_hello" / "__init__.py"
    init.write_text(init.read_text().replace(
        "        self.host.register_command(ShowHello, show)",
        "        raise RuntimeError('cannot register')"))
    report = authoring.check(project)
    assert any("cannot register" in each for each in report.errors)
    assert authoring.check(project, load=False).ok


def test_check_reads_each_stylesheet_with_the_theme_as_navigator_would(project):
    # An unclosed comment left out the cron plugin's whole sheet at every start, and nothing checked it.
    styles = project / "navigator_plugin_hello" / "styles"
    styles.mkdir()
    sheet = styles / "hello.nss"
    sheet.write_text("Dialog Button { fg: $dialog-label-normal-fg }\n", encoding="utf-8")
    report = authoring.check(project)
    assert report.ok and any("plugin_hello_hello: read with the default theme" in each for each in report.passed)
    sheet.write_text("/* an unclosed comment,\nDialog Button { dim: true }\n", encoding="utf-8")
    report = authoring.check(project)
    assert any(each.startswith("stylesheet: plugin_hello_hello:") for each in report.errors)


def test_the_skeleton_names_a_category_and_check_asks_for_tags(project):
    from navigator.lib.plugins import manifest

    toml = project / "navigator_plugin_hello" / "plugin.toml"
    assert manifest.read(toml).category == "other"
    report = authoring.check(project, load=False)
    assert any("no tags" in each for each in report.warnings)
    toml.write_text(toml.read_text().replace("tags = []", 'tags = ["hello", "example"]'))
    assert not any("no tags" in each for each in authoring.check(project, load=False).warnings)


def test_check_counts_each_catalogues_gaps(project):
    locales = project / "navigator_plugin_hello" / "locales"
    (locales / "lv.toml").write_text('[meta]\nname = "Latviešu"\n[strings]\n"Hello world" = "Sveika pasaule"\n')
    (locales / "de.toml").write_text('[meta]\nname = "Deutsch"\n[strings]\n')
    report = authoring.check(project, load=False)
    assert any("locales/de.toml: 2 of 2 untranslated" in each for each in report.warnings)
    assert any("locales/lv.toml: 1 of 2 untranslated" in each for each in report.warnings)


def test_check_takes_the_package_or_its_project_and_nothing_else(project, tmp_path):
    assert authoring.check(project / "navigator_plugin_hello", load=False).ok
    (tmp_path / "empty").mkdir()
    assert "no plugin package" in authoring.check(tmp_path / "empty").errors[0]


def test_nav_plugin_new_and_check(tmp_path):
    out = io.StringIO()
    assert cli.main(["new", "tool", "--dir", str(tmp_path / "tool")], out=out) == 0
    assert "nav --plugin-dev" in out.getvalue()
    out = io.StringIO()
    assert cli.main(["check", str(tmp_path / "tool"), "--no-load"], out=out) == 0
    assert "Fit for Navigator." in out.getvalue() and "  ok       plugin.toml: tool 0.1.0, API 1" in out.getvalue()
    shutil.rmtree(tmp_path / "tool" / "navigator_plugin_tool" / "hello_dialog")
    (tmp_path / "tool" / "navigator_plugin_tool" / "plugin.toml").write_text("id = [")
    out = io.StringIO()
    assert cli.main(["check", str(tmp_path / "tool")], out=out) == 1 and "1 error(s)." in out.getvalue()


def test_the_sandbox_keeps_a_test_off_the_users_files_and_puts_everything_back(tmp_path):
    from navkit.hooks import HOOKS
    from navigator.settings import SETTINGS, config_dir, data_dir

    before = os.environ.get("XDG_CONFIG_HOME")
    with Sandbox(tmp_path):
        assert config_dir() == tmp_path / "config" / "navigator" and data_dir() == tmp_path / "data" / "navigator"
        assert SETTINGS.system.on_error == "crash"
        HOOKS.on("file.saved", lambda call: None)
    assert os.environ.get("XDG_CONFIG_HOME") == before
    assert not HOOKS.has("file.saved")


def test_plugin_app_says_why_a_plugin_did_not_register(project, tmp_path):
    init = project / "navigator_plugin_hello" / "__init__.py"
    init.write_text(init.read_text() + "\nraise RuntimeError('broken on import')\n")
    with Sandbox(tmp_path / "sandbox"):
        with pytest.raises(AssertionError, match="broken on import"):
            plugin_app(project / "navigator_plugin_hello")
        with pytest.raises(AssertionError, match="not a plugin package"):
            plugin_app(tmp_path)


def test_a_wait_that_runs_out_is_named_by_its_own_place_not_its_first():
    """IDLE and LISTED are one object used many times: the report names the one that ran out."""
    from conftest import FakeTerminal

    from navkit.application import Application
    from navkit.widget import Widget

    app = Application(Widget(), terminal=FakeTerminal(80, 25))
    shared = Until(lambda a: not a.__dict__.get("stuck"), timeout=0.2)
    with pytest.raises(AssertionError, match=r"step 3:"):
        run_app(app, [shared, lambda a: a.__dict__.update(stuck=True), lambda a: None, shared])
