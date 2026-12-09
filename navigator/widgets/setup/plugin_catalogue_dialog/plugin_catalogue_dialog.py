"""The handlers behind ``plugin_catalogue_dialog.nml``: the index's entries in a grid, filtered as *Find* is
typed and sorted by a column's title, the button saying what it will do to the one under the cursor -- and doing it
there, the box staying open -- and *Update all*."""

from __future__ import annotations

from typing import Any, Callable

from navkit.i18n import tr, tr_n
from navkit.reactive import effect

from navml.widgets.dialog.control import escape_caption
from navml.widgets.dialog.dialog import Dialog

from navigator.widgets.setup.plugin_catalogue_dialog.catalogue_list import (
    AVAILABLE, INSTALLED, STATUS_ORDER, UNAVAILABLE, UPDATE, newest)


class PluginCatalogueDialog(Dialog):
    """*index* (``navigator.lib.plugins.index.Index``, fetched by the caller)
    and *have*, the installed plugins' versions by id."""

    def __init__(self, index: Any = None, have: dict[str, str] | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.index = index
        self.have = dict(have or {})
        self.entries.have = self.have
        #: What this box installed, in order (``store.Installed``): its answer.
        self.installed: list[Any] = []
        #: Whether an install is under way: a second double click, or *Update all* meanwhile, waits its turn
        #: by doing nothing.
        self.busy = False
        self.entries.filter_line = self.find.entry
        self.entries.sort = "id"
        self.shown: list[Any] = []
        self._words: str | None = None
        self._category: str | None = None
        from navigator.lib.plugins.manifest import category_caption

        #: *Category*'s choices, caption to id: *All* first, then those the index's plugins name.
        self.categories = {tr("All"): ""}
        self.categories.update((category_caption(each), each)
                               for each in (index.categories() if index is not None else []))
        self.category.choices = list(self.categories)
        self.category.value = tr("All")
        self._filter("")
        notes = list(getattr(index, "notes", []))
        self.note.text = escape_caption(notes[0]) if notes else ""

    @staticmethod
    def caption_width(text: str) -> int:
        """How many cells *text* takes drawn as a caption, its ``~`` marks gone (*Update all*'s width)."""
        from navkit.bidi import display_width
        from navkit.text import caption_runs

        return sum(display_width(run) for run, _ in caption_runs(text))

    def mounted(self) -> None:
        super().mounted()
        effect(self, PluginCatalogueDialog._follow)

    def _follow(self) -> None:
        """A word typed in *Find*, a category chosen, or the cursor moved (an effect)."""
        words = self.find.value
        category = self.categories.get(self.category.value, "")
        _ = self.entries.cursor
        if words != self._words or category != self._category:
            self._filter(words)
        self._describe()

    # -- what is listed -----------------------------------------------------------------------------

    def _key(self, entry: Any) -> Any:
        from navigator.lib.plugins.index import newer_key

        by = self.entries.sort
        if by == "status":
            return STATUS_ORDER[self.entries.status(entry)], entry.id
        if by == "name":
            return entry.name.casefold(), entry.id
        if by == "newest":
            return newer_key(newest(entry) or "0"), entry.id
        if by == "installed":
            return newer_key(self.have.get(entry.id, "0")), entry.id
        if by == "description":
            return entry.description.casefold(), entry.id
        if by == "category":
            from navigator.lib.plugins.manifest import CATEGORIES

            order = list(CATEGORIES)
            return (order.index(entry.category) if entry.category in order else len(order)), entry.id
        return entry.id

    def _filter(self, words: str) -> None:
        self._words = words
        self._category = self.categories.get(self.category.value, "")
        found = self.index.search(words, self._category) if self.index is not None else []
        self.shown = sorted(found, key=self._key, reverse=self.entries.descending)
        self.entries.items = list(self.shown)
        self.entries.cursor = 0
        installed = sum(1 for entry in self.shown if entry.id in self.have)
        updates = sum(1 for entry in self.shown if self.entries.status(entry) == UPDATE)
        parts = [tr_n("{n} plugin", "{n} plugins", len(self.shown))]
        if installed:
            parts.append(tr_n("{n} installed", "{n} installed", installed))
        if updates:
            parts.append(tr_n("{n} update", "{n} updates", updates))
        self.counts.text = escape_caption(", ".join(parts)) if self.shown else tr("No plugins")
        self._describe()

    async def on_sort_chosen(self, event: Any) -> bool:
        """A column's title pressed: sorted by it, pressed again the other way round."""
        selected = self.current
        if self.entries.sort == event.by:
            self.entries.descending = not self.entries.descending
        else:
            self.entries.sort, self.entries.descending = event.by, False
        self._filter(self._words or "")
        if selected is not None and selected in self.shown:
            self.entries.cursor = self.shown.index(selected)
        return True

    @property
    def current(self) -> Any:
        """The index entry under the cursor, or None when none is listed."""
        cursor = self.entries.cursor
        return self.shown[cursor] if 0 <= cursor < len(self.shown) else None

    # -- the one under the cursor -------------------------------------------------------------------

    def _describe(self) -> None:
        entry = self.current
        status = self.entries.status(entry) if entry is not None else None
        self.update_all_button.disabled = not self.updates()
        self.pick.text = {UPDATE: tr("~U~pdate"), INSTALLED: tr("Installed")}.get(status, tr("~I~nstall"))
        self.pick.disabled = status not in (UPDATE, AVAILABLE)
        if entry is None:
            self.about.text = ""
            return
        from navigator.lib.plugins.manifest import kind_line

        lines = [entry.description] if entry.description else []
        kind = kind_line(entry.category, entry.tags)
        if kind:
            lines.append(kind)
        if status == UNAVAILABLE:
            lines.append(tr("No release of it is for this Navigator, Python or machine."))
        else:
            if status == UPDATE:
                lines.append(tr("Version {installed} is installed; {latest} is newer.").format(
                    installed=self.have[entry.id], latest=newest(entry)))
            elif status == INSTALLED:
                lines.append(tr("Version {installed} is installed, the latest.").format(installed=self.have[entry.id]))
            lines.append(" — ".join(part for part in (entry.license, ", ".join(entry.maintainers), entry.homepage)
                                    if part))
        self.about.text = escape_caption("\n".join(lines))

    def accept(self) -> tuple[str, str, str] | None:
        """What the button would do to the plugin under the cursor: ``("install", id, version)``, or None."""
        entry = self.current
        if entry is None or self.entries.status(entry) not in (UPDATE, AVAILABLE):
            return None
        return "install", entry.id, newest(entry)

    def updates(self) -> list[Any]:
        """The index's entries with a newer usable release than the one installed, by id."""
        if self.index is None:
            return []
        return [entry for entry in sorted(self.index.plugins.values(), key=lambda each: each.id)
                if self.entries.status(entry) == UPDATE]

    # -- installing, the box staying open -------------------------------------------------------------

    async def install_current(self) -> None:
        """*Install* or *Update*: the newest usable release of the plugin under the cursor, for the next start."""
        from navigator.lib.plugins import index, store

        answer = self.accept()
        if answer is None or self.busy:
            return
        _, plugin_id, version = answer
        name = self.index.plugins[plugin_id].name
        self.busy = True
        try:
            outcome = await run_with_box(self.application, tr("Installing {name}").format(name=escape_caption(name)),
                                         lambda: index.install(self.index, plugin_id, version))
        except (store.StoreError, index.IndexError_, OSError) as error:
            outcome = None
            failure = str(error)
        finally:
            self.busy = False
        if outcome is None:
            await Dialog(title=tr("Plugin catalogue"), prompt=escape_caption(failure),
                         buttons="ok").execute(self.application)
            return
        self._installed([outcome.record])
        self._said(tr("Installed: {name} {version}").format(name=name, version=outcome.record.version) + "\n"
                   + tr("Changes take effect when Navigator restarts."))

    async def update_all(self) -> None:
        """*Update all*: every plugin with an update, in turn, under a progress bar; *Cancel* stops after the
        one being installed.  One that fails is said at the end, and the rest still update."""
        from navigator.lib.plugins import index, store
        from navigator.lib.system.job import Job

        todo = [(entry, newest(entry)) for entry in self.updates()]
        if not todo or self.busy:
            return
        self.busy = True
        job = Job()
        job.position, job.total, job.cancellable = 0, len(todo), True
        job.name = todo[0][0].name

        def work() -> tuple[list[Any], list[str]]:
            done, failed = [], []
            for number, (entry, version) in enumerate(todo):
                if job.stopped:
                    break
                job.position, job.name = number, entry.name
                try:
                    done.append(index.install(self.index, entry.id, version).record)
                except (store.StoreError, index.IndexError_, OSError) as error:
                    failed.append(f"{entry.name}: {error}")
            job.position = len(todo)
            return done, failed

        def refresh(box: Any) -> None:
            box.notice = tr("Updating {name} ({number} of {count})").format(
                name=job.name, number=min(job.position + 1, job.total), count=job.total)
            box.position, box.total = job.position, job.total

        try:
            done, failed = await run_with_box(self.application, tr("Updating {name} ({number} of {count})").format(
                name=job.name, number=1, count=len(todo)), work, job=job, refresh=refresh, delay=0)
        finally:
            self.busy = False
        self._installed(done)
        said = (tr("Updated: {plugins}").format(plugins=tr_n("{n} plugin", "{n} plugins", len(done))) + "\n"
                + tr("Changes take effect when Navigator restarts."))
        if failed:
            await Dialog(title=tr("Plugin catalogue"),
                         prompt=escape_caption(said + "\n\n" + tr("Not updated:") + "\n" + "\n".join(failed)),
                         buttons="ok").execute(self.application)
        else:
            self._said(said)

    def _installed(self, records: list[Any]) -> None:
        """*records* now installed: their versions in :attr:`have`, the grid's states and counts again, the
        cursor kept on its plugin."""
        if not records:
            return
        self.installed.extend(records)
        for record in records:
            self.have[record.id] = record.version
        selected = self.current
        self._filter(self._words or "")
        if selected is not None and selected in self.shown:
            self.entries.cursor = self.shown.index(selected)
        self._describe()

    def _said(self, text: str) -> None:
        """*text* in a toast, over the box."""
        shell = getattr(self.application, "shell", None)
        if shell is not None:
            shell.toast(escape_caption(text), title=tr("Plugin catalogue"))


async def run_with_box(app: Any, caption: str, work: Callable[[], Any], *, job: Any = None,
                       refresh: Callable[[Any], None] | None = None, delay: float | None = None) -> Any:
    """*work* on a thread, a box saying *caption* -- with a progress bar when *job* has a total -- while it takes
    long (at once with *delay* 0).  Without a *job* the box's Cancel only hides it: a download has no stop to
    check.  The Plugins box's reading of the index and installing from a file go through it too."""
    from navigator.lib.system.job import Job
    from navigator.lib.system.progress import PROGRESS_DELAY, run_with_progress
    from navigator.widgets.editor.loading import progress_box

    if job is None:
        job = Job()
        job.position = job.total = 0
        job.cancellable = False
    return await run_with_progress(app, work, job, lambda: progress_box(job, caption), refresh,
                                   delay=PROGRESS_DELAY if delay is None else delay)


__all__ = ["PluginCatalogueDialog", "run_with_box"]
