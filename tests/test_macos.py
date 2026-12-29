"""What changes off Linux, checked on Linux by pretending: plugins' ``platforms``, the drives'
capabilities, and File Manager Setup's greyed behaviours."""

import re
from pathlib import Path

import pytest

from navigator.lib.drives import base
from navigator.lib.plugins import manifest as manifests
from navigator.lib.plugins.index import parse
from navigator.widgets.setup.fm_setup_page import fm_setup_page

ROOT = Path(__file__).resolve().parent.parent

MANIFEST = '''id = "demo"
name = "Demo"
version = "1.0"
api = 1
entry = "navigator_plugin_demo:Demo"
'''


def test_platforms_are_read_and_checked():
    assert manifests.parse(MANIFEST).platforms == ()
    assert manifests.parse(MANIFEST + 'platforms = ["linux"]\n').platforms == ("linux",)
    with pytest.raises(manifests.ManifestError, match="platform 'windows'"):
        manifests.parse(MANIFEST + 'platforms = ["windows"]\n')


def test_a_plugin_for_another_system_does_not_load(monkeypatch):
    linux_only = manifests.parse(MANIFEST + 'platforms = ["linux"]\n')
    monkeypatch.setattr(manifests, "this_platform", lambda: "darwin")
    assert manifests.compatible(linux_only, "0.0.6", apis={1}) == "made for linux; this is darwin"
    assert manifests.compatible(manifests.parse(MANIFEST), "0.0.6", apis={1}) == ""
    monkeypatch.setattr(manifests, "this_platform", lambda: "linux")
    assert manifests.compatible(linux_only, "0.0.6", apis={1}) == ""


def test_the_index_offers_a_release_only_where_it_runs(monkeypatch):
    lock = {"python": "3.12", "platform": "any", "dependencies": []}
    release = {"version": "1.0", "api": 1, "wheel": {"url": "x.whl", "sha256": "0" * 64}, "locks": [lock]}
    index = parse({"schema": 1, "plugins": {"demo": {"name": "Demo", "versions": [{**release, "platforms": ["linux"]}]},
                                            "any": {"name": "Any", "versions": [release]}}})
    monkeypatch.setattr(manifests, "this_platform", lambda: "darwin")
    assert index.plugins["demo"].usable("0.0.6", {1}, "3.12", "darwin_arm64") == []
    assert len(index.plugins["any"].usable("0.0.6", {1}, "3.12", "darwin_arm64")) == 1


@pytest.mark.parametrize("plugin", ["processes", "services", "snapshots", "vaults", "packages", "tags"])
def test_the_linux_bound_plugins_say_so(plugin):
    found = manifests.read(ROOT / "plugins" / plugin / f"navigator_plugin_{plugin}" / "plugin.toml")
    assert found.platforms == ("linux",)


def test_off_linux_the_local_disk_has_no_xattrs_or_flags():
    assert base.LOCAL_CAPABILITIES == base.EVERYTHING - base.LINUX_ONLY
    assert base.LINUX_ONLY <= {base.XATTR, base.FSFLAGS}


def test_the_behaviour_captions_are_the_markups():
    markup = (ROOT / "navigator/widgets/setup/fm_setup_page/fm_setup_page.nml").read_text()
    items = re.search(r'id: behavior\n(?:.*\n)*?\s+items: (\[.*\])', markup).group(1)
    captions = tuple(item.replace("~", "") for item in eval(items))  # a literal list of strings
    assert captions == fm_setup_page.BEHAVIOR_ITEMS
    mask = fm_setup_page.linux_only_mask(list(captions))
    greyed = [caption for index, caption in enumerate(captions) if not mask >> index & 1]
    assert greyed == ["ENTER mounts disc images", "F8 moves to Trash", "Pass other files to desktop"]
