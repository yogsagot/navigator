"""The base class of a Navigator plugin: what a plugin author subclasses.

A plugin is a Python package with a ``plugin.toml`` (:mod:`navigator.lib.plugins.manifest`)
whose ``entry`` names a subclass of :class:`Plugin`::

    from navigator.plugin import Plugin

    class GitPlugin(Plugin):
        sections = (GitSettings,)          # [plugin_git] in navigator.ini
        models = (GitCache,)               # tables plugin_git_*

        def register(self) -> None:        # before any screen
            self.host.on("file.saved", self.saved)

        async def start(self, app) -> None:    # the desktop is up
            self.host.add_menu_item(app.shell.menu.utilities, "~G~it status", ShowStatus)

What the package holds is registered **before** :meth:`Plugin.register`, by
where it is -- nothing to call for it:

* its ``.nml`` components and ``locales/*.toml`` catalogues (``host.register_package``);
* ``docs/<language>/*.md``, its F1 help pages (``host.register_help``);
* ``styles/*.nss``, each a stylesheet named ``plugin_<id>_<stem>``;
* ``layers/<file>.ini``, sections for ``extensions.ini``, ``viewers.ini``,
  ``macros.ini``... (``host.add_config_layer``);
* :attr:`Plugin.sections` and :attr:`Plugin.models`.

Everything a plugin registers goes through :attr:`Plugin.host` and is taken
away with it.  Changes to which plugins are installed or enabled take effect
when Navigator next starts: a plugin is never unloaded while it runs.

**This module, ``Host`` and the declared hooks are the plugin API** that
:data:`API_VERSION` numbers.  A plugin may reach into the rest of Navigator --
any part of it -- but that is not versioned: the manifest's ``navigator``
range says which releases it was tested with.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar

if TYPE_CHECKING:
    from navigator.lib.plugins import Host
    from navigator.lib.plugins.manifest import Manifest

__all__ = ["API_VERSION", "SUPPORTED_APIS", "Plugin"]

#: The plugin API this Navigator offers: a manifest's ``api``.
API_VERSION = 1
#: Every ``api`` a plugin may have been written for and still load.
SUPPORTED_APIS = frozenset({1})


class Plugin:
    """One plugin, made by the loader once its package is imported.

    Override what it needs of :meth:`register`, :meth:`start` and :meth:`stop`;
    each failing is reported and leaves the plugin out, never Navigator.
    """

    #: ``navigator.settings.Section`` classes registered before :meth:`register`:
    #: each named ``plugin_<id>`` or ``plugin_<id>_<x>``.
    sections: ClassVar[tuple[type, ...]] = ()
    #: ``navkit.database.Model`` classes of its own; each table is named
    #: ``plugin_<id>_...``.  Made and migrated when first used, as Navigator's are.
    models: ClassVar[tuple[type, ...]] = ()

    def __init__(self, manifest: Manifest, host: Host) -> None:
        self.manifest = manifest
        #: Its way into Navigator: every ``register_*``, undone with the plugin.
        self.host = host

    @property
    def id(self) -> str:
        """The plugin's id, from its manifest."""
        return self.manifest.id

    @property
    def name(self) -> str:
        """The plugin's name, from its manifest."""
        return self.manifest.name

    @property
    def version(self) -> str:
        """The plugin's version, from its manifest."""
        return self.manifest.version

    # -- what Navigator calls ----------------------------------------------------------------

    def register(self) -> None:
        """Once, before any screen exists: subscribe to hooks, register what
        has to be there when the desktop is made (commands, columns, schemes)."""

    async def start(self, app: Any) -> None:
        """The desktop is up (may be a plain ``def``): add menu items, keys,
        windows.  Given ten seconds; a dialog is started, never waited for."""

    async def stop(self, app: Any) -> None:
        """On the way out, after the desktop was saved (may be a plain ``def``).
        What :attr:`host` registered is taken away by Navigator after it."""

    # -- what a plugin has at hand -----------------------------------------------------------

    @property
    def settings(self) -> Any:
        """Its first section's values (``SETTINGS.plugin_<id>``), once registered."""
        if not self.sections:
            raise AttributeError(f"plugin {self.id} has no settings section")
        from navigator.settings import SETTINGS

        return getattr(SETTINGS, self.sections[0].name)

    @property
    def data_dir(self) -> Path:
        """``$XDG_DATA_HOME/navigator/plugin-data/<id>``, made when first asked:
        files it keeps.  Removing the plugin with its data deletes it."""
        from navigator.settings import data_dir

        return _made(data_dir() / "plugin-data" / self.id)

    @property
    def cache_dir(self) -> Path:
        """``$XDG_CACHE_HOME/navigator/plugin-cache/<id>``, made when first
        asked: what can be deleted at any time."""
        from navigator.settings import cache_dir

        return _made(cache_dir() / "plugin-cache" / self.id)

    def log(self, error: BaseException, context: str = "") -> None:
        """*error* in ``errors.log``, as the plugin's -- for one it caught."""
        from navigator.lib.system import errorlog

        errorlog.append(error, f"plugin {self.id}" + (f": {context}" if context else ""))


def _made(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path
