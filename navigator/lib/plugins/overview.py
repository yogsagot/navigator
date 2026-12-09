"""What Options > Plugins lists: each plugin as this run has it, and as the
next start will.

Nothing changes in a running Navigator (:mod:`.store`), so a row has two
sides: :attr:`Row.now`, what this run loaded, and :attr:`Row.next`, what the
next start will do -- read from the disk as that start would read it
(``plugins/``, the store, the entry points; the ``[plugins]`` section),
nothing imported.  The box shows the change waiting, else the state now.
:func:`gather` reads the disk: call it on a thread.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

__all__ = ["Row", "gather"]


@dataclass
class Row:
    """One plugin as Options > Plugins and ``nav plugin list`` show it: this run's state and the next start's."""

    id: str
    name: str
    #: The version the next start loads ("" when it loads none); else this run's.
    version: str
    #: This run: ``running``, ``off`` (disabled), ``failed``, ``incompatible``,
    #: or ``absent`` (installed since it started).
    now: str
    #: The next start: ``on``, ``off``, ``failed``, ``incompatible``, ``removed``.
    next: str
    #: Where it comes from: ``folder`` (``plugins/``), ``store`` (installed by
    #: Navigator), ``pip`` (an entry point), ``dev`` (``--plugin-dev``).
    kind: str
    source: str = ""
    description: str = ""
    #: Why it failed or is left out, as the loader said it.
    error: str = ""
    #: The version this run loaded, when another one is installed for the next.
    running_version: str = ""
    #: Its page in Options > Settings, if it registered one.
    settings_page: str = ""
    #: Its ``plugin.toml``'s category and tags.
    category: str = ""
    tags: tuple[str, ...] = ()

    @property
    def removable(self) -> bool:
        """Only what Navigator installed it can remove; pip's is pip's, a
        directory's the user's."""
        return self.kind == "store" and self.next != "removed"

    @property
    def enabled_next(self) -> bool:
        """Whether the next start loads it: neither turned off nor removed."""
        return self.next not in ("off", "removed")

    @property
    def pending(self) -> str:
        """What waits for a restart: ``on``, ``off``, ``removed``, ``version``, or ``""``."""
        if self.next == "removed":
            return "removed"
        if self.now in ("running",) and self.next == "off":
            return "off"
        if self.now in ("off", "absent") and self.next == "on":
            return "on"
        if self.running_version and self.running_version != self.version and self.next == "on":
            return "version"
        return ""


def _kind(record: Any, folders: tuple[str, ...]) -> str:
    source = record.source
    if source.startswith("installed "):
        return "store"
    if source.startswith("entry point "):
        return "pip"
    if record.path_entry is not None and record.path_entry not in folders:
        return "dev"
    return "folder"


def _state_now(state: str) -> str:
    """A loader's state (``registered``...) as :attr:`Row.now` says it."""
    return {"registered": "running", "started": "running", "stopped": "running", "disabled": "off"}.get(state, state)


def gather(running: Any, settings_path: Path, *, store_base: Path | None = None,
           entry_points: list[Any] | None = None, folder: Path | None = None) -> list[Row]:
    """The rows, by name: *running* (this run's ``Plugins``) beside what the
    next start would find.  Reads the disk; on a thread."""
    from navigator.lib.plugins import Plugins, configured, directory, store
    from navigator.settings import Settings, cache_dir
    from navigator.widgets.setup import added_pages

    file = Settings()
    if settings_path.exists():
        file.load(settings_path)
    _, disabled = configured(file.extras.get("plugins", {}))
    installed = store.installed(store_base)
    removing = {each.id for each in installed if each.removing}
    place = directory() if folder is None else folder
    upcoming = Plugins.discover(folder=place, disabled=disabled, entry_points=entry_points,
                                cache=cache_dir() / "plugins.json",
                                store=[each for each in installed if not each.removing])
    folders = (str(place),)
    pages = {page.owner: page.id for page in added_pages.ADDED_PAGES.values() if page.owner}
    # The first record of a name, as ``Plugins.get`` has it: the one that runs.
    now: dict[str, Any] = {}
    for record in running:
        now.setdefault(record.name, record)
    rows: dict[str, Row] = {}
    for record in upcoming:
        manifest = record.manifest
        state = {"found": "on", "disabled": "off"}.get(record.state, record.state)
        current = now.get(record.name)
        this_run = "absent" if current is None else _state_now(current.state)
        running_version = current.manifest.version if current is not None and current.manifest else ""
        rows[record.name] = Row(
            record.name, manifest.name if manifest else record.name, manifest.version if manifest else "",
            this_run, state, _kind(record, folders), record.source,
            manifest.description if manifest else "", record.error or (current.error if current else ""),
            running_version, pages.get(record.name, ""),
            manifest.category if manifest else "", manifest.tags if manifest else ())
    # Loaded now and gone by the next start: removed, its directory taken away, uninstalled by pip.
    for name, record in now.items():
        if name in rows:
            continue
        manifest = record.manifest
        this_run = _state_now(record.state)
        rows[name] = Row(name, manifest.name if manifest else name, manifest.version if manifest else "",
                         this_run, "removed", "store" if name in removing else _kind(record, folders),
                         record.source, manifest.description if manifest else "", record.error,
                         settings_page=pages.get(name, ""), category=manifest.category if manifest else "",
                         tags=manifest.tags if manifest else ())
    return sorted(rows.values(), key=lambda row: row.name.lower())
