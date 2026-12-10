# navml: generated
"""Generated from ``project_window.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.events import Event as _Event
from navkit.reactive import bind as _bind
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navigator.widgets.editor.edit_window import EditWindow    # project_window.nml:1
from navigator_plugin_projects.commands import ProjectFocus    # project_window.nml:2
from navigator_plugin_projects.project_tree import ProjectTree    # project_window.nml:3
from navml.widgets.dialog.commands import NextTab, PreviousTab    # project_window.nml:4
from navml.widgets.tab_strip import TabStrip    # project_window.nml:5

__navml_component__ = "ProjectWindow"

__all__ = ["ProjectWindow"]


class ProjectWindow(EditWindow, _Component):
    """File > Projects: a folder opened as a project (a departure, asked for: DOS

    Navigator had no projects).  An Edit window -- its *Editor* menu, info
    line, find bar and saving -- with the folder's tree down the left, a
    divider to drag between the two, and a tab for each file opened from the
    tree above the text.  There is one ``FileEditor``; a tab switched to puts
    its text in it and the one left is parked, its buffer, undo and place
    kept (``FileEditor.park``/``resume``).
    """

    #: The document this class was generated from.
    __navml_source__ = "project_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # project_window.nml:29
        'ctrl+tab': NextTab,    # project_window.nml:30
        'ctrl+shift+tab': PreviousTab,    # project_window.nml:31
        'alt+f1': ProjectFocus,    # project_window.nml:32
    }

    #: The tree's width, the divider's column after it: dragged, and kept
    #: with the project.
    tree_width: int = _reactive(24)    # project_window.nml:19

    #: The tab shown, -1 while none is open.
    current = _reactive(factory=lambda: -1)    # project_window.nml:21

    #: Ids, annotated so the hand-written half completes them.
    tree: ProjectTree    # project_window.nml:40
    tabs: TabStrip    # project_window.nml:48

    #: The commands this component handles.
    async def on_next_tab(self, event: _Any) -> bool:    # project_window.nml:35
        """``NextTab``."""
        self.step_tab(1)
        return True

    async def on_previous_tab(self, event: _Any) -> bool:    # project_window.nml:36
        """``PreviousTab``."""
        self.step_tab(-1)
        return True

    async def on_project_focus(self, event: _Any) -> bool:    # project_window.nml:37
        """``ProjectFocus``."""
        self.switch_focus()
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_tree_chosen(self, event: _Event) -> bool:    # project_window.nml:40
        """``tree`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_tabs_tab_closing(self, event: _Event) -> bool:    # project_window.nml:48
        """``tabs`` raised an event whose handler is ``on_tab_closing``."""
        return False

    async def on_tabs_tab_moved(self, event: _Event) -> bool:    # project_window.nml:48
        """``tabs`` raised an event whose handler is ``on_tab_moved``."""
        return False

    async def on_tabs_tab_selected(self, event: _Event) -> bool:    # project_window.nml:48
        """``tabs`` raised an event whose handler is ``on_tab_selected``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.tree = ProjectTree(parent=self)    # project_window.nml:39
        self.tabs = TabStrip(parent=self)    # project_window.nml:47

        self.help_topic = 'plugin_projects/README.md'    # project_window.nml:15
        self.area_left = _bind(lambda _o: 2 + self.tree_width)    # project_window.nml:23
        self.area_top = 3    # project_window.nml:25
        self.shows_text = _bind(lambda _o: self.current >= 0)    # project_window.nml:26
        self.first_focus = _bind(    # project_window.nml:27
            lambda _o: self.editor if self.current >= 0 else self.tree
        )

        self.tree.x = 1    # project_window.nml:41
        self.tree.width = _bind(lambda _o: self.tree_width)    # project_window.nml:42
        self.tree.y = 1    # project_window.nml:44
        self.tree.height = _bind(lambda _o: max(0, _o.parent.height - 2))    # project_window.nml:45
        self.tree.on_chosen = self.on_tree_chosen    # project_window.nml:40

        self.tabs.x = _bind(lambda _o: self.area_left)    # project_window.nml:49
        self.tabs.y = 1    # project_window.nml:50
        self.tabs.width = _bind(    # project_window.nml:51
            lambda _o: max(0, _o.parent.width - 1 - self.area_left)
        )
        self.tabs.height = 1    # project_window.nml:52
        self.tabs.current = _bind(lambda _o: self.current)    # project_window.nml:53
        self.tabs.on_tab_closing = self.on_tabs_tab_closing    # project_window.nml:48
        self.tabs.on_tab_moved = self.on_tabs_tab_moved    # project_window.nml:48
        self.tabs.on_tab_selected = self.on_tabs_tab_selected    # project_window.nml:48

        self._navml_built(__class__)
