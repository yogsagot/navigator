# navml: generated
"""Generated from ``settings_page.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navml.widgets.dialog.check_boxes import CheckBoxes    # settings_page.nml:1
from navml.widgets.dialog.masked_field import MaskedField    # settings_page.nml:2
from navigator.widgets.setup.settings_page import SettingsPage    # settings_page.nml:3

__navml_component__ = "GitSettingsPage"

__all__ = ["GitSettingsPage"]


class GitSettingsPage(SettingsPage, _Component):
    """Options > Settings > Git: ``[plugin_git]`` -- how many commits the Log

    reads at a time, whether it draws the graph, whether it opens on every
    branch, and whether the panels show git's status.  A page a plugin adds (``host.register_settings_page``); each control
    says the setting it edits (``key:``), and ``SettingsPage`` does the rest.
    """

    #: The document this class was generated from.
    __navml_source__ = "settings_page.nml"

    help_topic = 'plugin_git/README.md#settings'    # settings_page.nml:10
    section_name = 'plugin_git'    # settings_page.nml:11

    #: The caption on its tab, which *Settings* gives it.
    title: str = _reactive('Git')    # settings_page.nml:14

    #: Ids, annotated so the hand-written half completes them.
    log_limit: MaskedField    # settings_page.nml:17
    show_graph: CheckBoxes    # settings_page.nml:28
    all_branches: CheckBoxes    # settings_page.nml:37
    panel_status: CheckBoxes    # settings_page.nml:47

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.log_limit = MaskedField(parent=self)    # settings_page.nml:16
        self.show_graph = CheckBoxes(parent=self)    # settings_page.nml:27
        self.all_branches = CheckBoxes(parent=self)    # settings_page.nml:36
        self.panel_status = CheckBoxes(parent=self)    # settings_page.nml:46

        self.log_limit.key = 'log_limit'    # settings_page.nml:18
        self.log_limit.x = 3    # settings_page.nml:19
        self.log_limit.y = 1    # settings_page.nml:20
        self.log_limit.width = 40    # settings_page.nml:21
        self.log_limit.label_text = _bind(    # settings_page.nml:22
            lambda _o: _tr('~C~ommits read at a time'),
            yielding=True,
        )
        self.log_limit.label_width = 32    # settings_page.nml:23
        self.log_limit.mask = '99999'    # settings_page.nml:24
        self.log_limit.page_keys = False    # settings_page.nml:25

        self.show_graph.key = 'show_graph'    # settings_page.nml:29
        self.show_graph.x = 2    # settings_page.nml:30
        self.show_graph.y = 3    # settings_page.nml:31
        self.show_graph.width = 40    # settings_page.nml:32
        self.show_graph.height = 1    # settings_page.nml:33
        self.show_graph.items = _bind(    # settings_page.nml:34
            lambda _o: [_tr('Draw the commit ~g~raph')],
            yielding=True,
        )

        self.all_branches.key = 'all_branches'    # settings_page.nml:38
        self.all_branches.x = 2    # settings_page.nml:39
        self.all_branches.y = 4    # settings_page.nml:40
        self.all_branches.width = 40    # settings_page.nml:41
        self.all_branches.height = 1    # settings_page.nml:42
        self.all_branches.items = _bind(    # settings_page.nml:43
            lambda _o: [_tr('Open the Log on ~a~ll branches')],
            yielding=True,
        )

        self.panel_status.key = 'panel_status'    # settings_page.nml:48
        self.panel_status.x = 2    # settings_page.nml:49
        self.panel_status.y = 5    # settings_page.nml:50
        self.panel_status.width = 40    # settings_page.nml:51
        self.panel_status.height = 1    # settings_page.nml:52
        self.panel_status.items = _bind(    # settings_page.nml:53
            lambda _o: [_tr('Git ~s~tatus')],
            yielding=True,
        )

        self._navml_built(__class__)
