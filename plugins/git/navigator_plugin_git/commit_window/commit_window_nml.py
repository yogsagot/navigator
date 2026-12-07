# navml: generated
"""Generated from ``commit_window.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.events import Event as _Event
from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind

from navml.component import Component as _Component
from navigator.widgets.manager.commands import Rescan    # commit_window.nml:1
from navigator_plugin_git.commands import GitCommitNow, GitEditFile, GitEditMessage, GitRollback, GitShowDiff, GitStage, GitStageAll, GitUnstageAll, ShowGitBranches, ShowGitLog    # commit_window.nml:2
from navigator_plugin_git.file_list import FileList    # commit_window.nml:3
from navml.commands import CloseWindow    # commit_window.nml:4
from navml.widgets.dialog.button import Button    # commit_window.nml:5
from navml.widgets.dialog.check_boxes import CheckBoxes    # commit_window.nml:6
from navml.widgets.dialog.field import Field    # commit_window.nml:7
from navml.widgets.dialog.static_text import StaticText    # commit_window.nml:8
from navml.widgets.menu.menu_item import MenuItem    # commit_window.nml:9
from navml.widgets.menu.menu_line import MenuLine    # commit_window.nml:10
from navml.widgets.menu.sub_menu import SubMenu    # commit_window.nml:11
from navml.widgets.window import Window    # commit_window.nml:12

__navml_component__ = "CommitWindow"

__all__ = ["CommitWindow"]


class CommitWindow(Window, _Component):
    """Utilities > Git > Commit: PyCharm's Commit tool window in a window of its own.

    The work tree's changes under their groups -- *Staged*, *Changes*,
    *Conflicts*, *Untracked* -- each file with the letter the panels give it.
    Space or Ins stages the file under the cursor, or unstages it (PyCharm's
    check boxes); Gray+ stages every change, Gray- unstages everything.  Enter
    or F3 shows it beside its other version (HEAD and the index for a staged
    one, the index and the file for the rest), F4 edits it.  Under the list the
    message -- a line, or the whole of it in the editor with *Message...* --
    *Amend*, and *Commit*, greyed until something is staged and there is a
    message.  Read again on Ctrl+R and whenever Navigator saves a file or ends
    an operation.
    """

    #: The document this class was generated from.
    __navml_source__ = "commit_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # commit_window.nml:32
        'escape': CloseWindow,    # commit_window.nml:33
        'ctrl+r': Rescan,    # commit_window.nml:34
        'alt+r': Rescan,    # commit_window.nml:35
        'space': GitStage,    # commit_window.nml:36
        'insert': GitStage,    # commit_window.nml:37
        'kp_plus': GitStageAll,    # commit_window.nml:38
        'kp_minus': GitUnstageAll,    # commit_window.nml:39
        'f3': GitShowDiff,    # commit_window.nml:40
        'f4': GitEditFile,    # commit_window.nml:41
        'ctrl+enter': GitCommitNow,    # commit_window.nml:42
    }

    #: Ids, annotated so the hand-written half completes them.
    changes: FileList    # commit_window.nml:60
    status: StaticText    # commit_window.nml:70
    message: Field    # commit_window.nml:78
    amend: CheckBoxes    # commit_window.nml:89
    commit_button: Button    # commit_window.nml:99
    message_button: Button    # commit_window.nml:110
    rollback_button: Button    # commit_window.nml:121
    close_button: Button    # commit_window.nml:132
    git_menu: SubMenu    # commit_window.nml:143

    #: The commands this component handles itself.
    async def on_rescan(self, event: _Any) -> bool:    # commit_window.nml:46
        """``Rescan``."""
        self.reload()
        return True

    async def on_git_stage(self, event: _Any) -> bool:    # commit_window.nml:47
        """``GitStage``."""
        self.spawn(self.toggle_stage())
        return True

    async def on_git_stage_all(self, event: _Any) -> bool:    # commit_window.nml:48
        """``GitStageAll``."""
        self.spawn(self.stage_all(True))
        return True

    async def on_git_unstage_all(self, event: _Any) -> bool:    # commit_window.nml:49
        """``GitUnstageAll``."""
        self.spawn(self.stage_all(False))
        return True

    async def on_git_show_diff(self, event: _Any) -> bool:    # commit_window.nml:50
        """``GitShowDiff``."""
        self.spawn(self.show_diff())
        return True

    async def on_git_edit_file(self, event: _Any) -> bool:    # commit_window.nml:51
        """``GitEditFile``."""
        self.spawn(self.edit_file())
        return True

    async def on_git_rollback(self, event: _Any) -> bool:    # commit_window.nml:52
        """``GitRollback``."""
        self.spawn(self.rollback())
        return True

    async def on_git_commit_now(self, event: _Any) -> bool:    # commit_window.nml:53
        """``GitCommitNow``."""
        self.spawn(self.commit())
        return True

    async def on_git_edit_message(self, event: _Any) -> bool:    # commit_window.nml:54
        """``GitEditMessage``."""
        self.spawn(self.edit_message())
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_changes_chosen(self, event: _Event) -> bool:    # commit_window.nml:60
        """``changes`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_changes_sort_chosen(self, event: _Event) -> bool:    # commit_window.nml:60
        """``changes`` raised an event whose handler is ``on_sort_chosen``."""
        return False

    async def on_commit_button_click(self, event: _Event) -> bool:    # commit_window.nml:99
        """``commit_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_message_button_click(self, event: _Event) -> bool:    # commit_window.nml:110
        """``message_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_rollback_button_click(self, event: _Event) -> bool:    # commit_window.nml:121
        """``rollback_button`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.changes = FileList(parent=self)    # commit_window.nml:59
        self.status = StaticText(parent=self)    # commit_window.nml:69
        self.message = Field(parent=self)    # commit_window.nml:77
        self.amend = CheckBoxes(parent=self)    # commit_window.nml:88
        self.commit_button = Button(parent=self)    # commit_window.nml:98
        self.message_button = Button(parent=self)    # commit_window.nml:109
        self.rollback_button = Button(parent=self)    # commit_window.nml:120
        self.close_button = Button(parent=self)    # commit_window.nml:131
        self.git_menu = SubMenu(parent=self)    # commit_window.nml:142
        _w1 = MenuItem(parent=self.git_menu)    # commit_window.nml:145
        _w2 = MenuLine(parent=self.git_menu)    # commit_window.nml:146
        _w3 = MenuItem(parent=self.git_menu)    # commit_window.nml:147
        _w4 = MenuItem(parent=self.git_menu)    # commit_window.nml:148
        _w5 = MenuItem(parent=self.git_menu)    # commit_window.nml:149
        _w6 = MenuItem(parent=self.git_menu)    # commit_window.nml:150
        _w7 = MenuItem(parent=self.git_menu)    # commit_window.nml:151
        _w8 = MenuItem(parent=self.git_menu)    # commit_window.nml:152
        _w9 = MenuLine(parent=self.git_menu)    # commit_window.nml:153
        _w10 = MenuItem(parent=self.git_menu)    # commit_window.nml:154
        _w11 = MenuItem(parent=self.git_menu)    # commit_window.nml:155
        _w12 = MenuLine(parent=self.git_menu)    # commit_window.nml:156
        _w13 = MenuItem(parent=self.git_menu)    # commit_window.nml:157
        _w14 = MenuItem(parent=self.git_menu)    # commit_window.nml:158
        _w15 = MenuLine(parent=self.git_menu)    # commit_window.nml:159
        _w16 = MenuItem(parent=self.git_menu)    # commit_window.nml:160

        self.help_topic = 'plugin_git/README.md#the-commit-window'    # commit_window.nml:27
        self.title = _bind(lambda _o: _tr('Git commit'), yielding=True)    # commit_window.nml:28
        self.min_width = 60    # commit_window.nml:29
        self.min_height = 14    # commit_window.nml:30
        self.first_focus = _bind(lambda _o: self.changes)    # commit_window.nml:56
        self.local_menu = _bind(lambda _o: self.git_menu)    # commit_window.nml:57

        self.changes.framed = False    # commit_window.nml:61
        self.changes.x = 1    # commit_window.nml:63
        self.changes.width = _bind(lambda _o: max(0, _o.parent.width - 1))    # commit_window.nml:64
        self.changes.y = 1    # commit_window.nml:65
        self.changes.height = _bind(lambda _o: max(0, _o.parent.height - 7))    # commit_window.nml:66
        self.changes.on_chosen = self.on_changes_chosen    # commit_window.nml:60
        self.changes.on_sort_chosen = self.on_changes_sort_chosen    # commit_window.nml:60

        self.status.height = 1    # commit_window.nml:71
        self.status.x = 2    # commit_window.nml:73
        self.status.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # commit_window.nml:74
        self.status.y = _bind(    # commit_window.nml:75
            lambda _o: max(0, _o.parent.height - 5 - _o.height)
        )

        self.message.label_text = _bind(    # commit_window.nml:79
            lambda _o: _tr('~M~essage'),
            yielding=True,
        )
        self.message.label_width = 10    # commit_window.nml:80
        self.message.history_id = 'plugin_git_message'    # commit_window.nml:81
        self.message.height = 1    # commit_window.nml:82
        self.message.x = 2    # commit_window.nml:84
        self.message.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # commit_window.nml:85
        self.message.y = _bind(    # commit_window.nml:86
            lambda _o: max(0, _o.parent.height - 4 - _o.height)
        )

        self.amend.x = 2    # commit_window.nml:90
        self.amend.width = 20    # commit_window.nml:91
        self.amend.height = 1    # commit_window.nml:92
        self.amend.items = _bind(lambda _o: [_tr('~A~mend')], yielding=True)    # commit_window.nml:95
        self.amend.tooltips = _bind(    # commit_window.nml:96
            lambda _o: [_tr('Change the last commit instead of making a new one')],
            yielding=True,
        )
        self.amend.y = _bind(    # commit_window.nml:94
            lambda _o: max(0, _o.parent.height - 3 - _o.height)
        )

        self.commit_button.text = _bind(    # commit_window.nml:100
            lambda _o: _tr('~C~ommit'),
            yielding=True,
        )
        self.commit_button.default = True    # commit_window.nml:101
        self.commit_button.width = 14    # commit_window.nml:102
        self.commit_button.height = 2    # commit_window.nml:103
        self.commit_button.command = GitCommitNow    # commit_window.nml:107
        self.commit_button.x = 2    # commit_window.nml:105
        self.commit_button.y = _bind(    # commit_window.nml:106
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.commit_button.on_click = self.on_commit_button_click    # commit_window.nml:99

        self.message_button.text = _bind(    # commit_window.nml:111
            lambda _o: _tr('Me~s~sage...'),
            yielding=True,
        )
        self.message_button.width = 14    # commit_window.nml:112
        self.message_button.height = 2    # commit_window.nml:113
        self.message_button.command = GitEditMessage    # commit_window.nml:117
        self.message_button.tooltip = _bind(    # commit_window.nml:118
            lambda _o: _tr('Write the whole message in the editor'),
            yielding=True,
        )
        self.message_button.x = _bind(    # commit_window.nml:115
            lambda _o: self.commit_button.x + self.commit_button.width + 1
        )
        self.message_button.y = _bind(    # commit_window.nml:116
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.message_button.on_click = self.on_message_button_click    # commit_window.nml:110

        self.rollback_button.text = _bind(    # commit_window.nml:122
            lambda _o: _tr('~R~ollback...'),
            yielding=True,
        )
        self.rollback_button.width = 14    # commit_window.nml:123
        self.rollback_button.height = 2    # commit_window.nml:124
        self.rollback_button.command = GitRollback    # commit_window.nml:128
        self.rollback_button.tooltip = _bind(    # commit_window.nml:129
            lambda _o: _tr('Undo the changes to the file under the cursor'),
            yielding=True,
        )
        self.rollback_button.x = _bind(    # commit_window.nml:126
            lambda _o: self.message_button.x + self.message_button.width + 1
        )
        self.rollback_button.y = _bind(    # commit_window.nml:127
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.rollback_button.on_click = self.on_rollback_button_click    # commit_window.nml:121

        self.close_button.text = _bind(lambda _o: _tr('Close'), yielding=True)    # commit_window.nml:133
        self.close_button.width = 11    # commit_window.nml:134
        self.close_button.height = 2    # commit_window.nml:135
        self.close_button.x = _bind(    # commit_window.nml:137
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.close_button.y = _bind(    # commit_window.nml:138
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        async def _on_click(event):    # commit_window.nml:139
            self.request_close()
            return True
        self.close_button.on_click = _on_click

        self.git_menu.text = _bind(lambda _o: _tr('~G~it'), yielding=True)    # commit_window.nml:142
        self.git_menu.after = 'File'    # commit_window.nml:142
        self.git_menu.tooltip = _bind(    # commit_window.nml:144
            lambda _o: _tr("Stage, compare and commit the work tree's changes"),
            yielding=True,
        )

        _w1.text = _bind(lambda _o: _tr('~R~e-read'), yielding=True)    # commit_window.nml:145
        _w1.command = Rescan    # commit_window.nml:145
        _w1.key = 'Ctrl-R'    # commit_window.nml:145

        _w3.text = _bind(lambda _o: _tr('~S~tage or unstage'), yielding=True)    # commit_window.nml:147
        _w3.command = GitStage    # commit_window.nml:147
        _w3.key = 'Space'    # commit_window.nml:147

        _w4.text = _bind(lambda _o: _tr('Stage ~a~ll'), yielding=True)    # commit_window.nml:148
        _w4.command = GitStageAll    # commit_window.nml:148
        _w4.key = 'Gray +'    # commit_window.nml:148

        _w5.text = _bind(lambda _o: _tr('~U~nstage all'), yielding=True)    # commit_window.nml:149
        _w5.command = GitUnstageAll    # commit_window.nml:149
        _w5.key = 'Gray -'    # commit_window.nml:149

        _w6.text = _bind(lambda _o: _tr('~D~iff'), yielding=True)    # commit_window.nml:150
        _w6.command = GitShowDiff    # commit_window.nml:150
        _w6.key = 'F3'    # commit_window.nml:150

        _w7.text = _bind(lambda _o: _tr('~E~dit file'), yielding=True)    # commit_window.nml:151
        _w7.command = GitEditFile    # commit_window.nml:151
        _w7.key = 'F4'    # commit_window.nml:151

        _w8.text = _bind(lambda _o: _tr('R~o~llback...'), yielding=True)    # commit_window.nml:152
        _w8.command = GitRollback    # commit_window.nml:152

        _w10.text = _bind(lambda _o: _tr('~M~essage...'), yielding=True)    # commit_window.nml:154
        _w10.command = GitEditMessage    # commit_window.nml:154

        _w11.text = _bind(lambda _o: _tr('~C~ommit'), yielding=True)    # commit_window.nml:155
        _w11.command = GitCommitNow    # commit_window.nml:155
        _w11.key = 'Ctrl-Enter'    # commit_window.nml:155

        _w13.text = _bind(lambda _o: _tr('Lo~g~'), yielding=True)    # commit_window.nml:157
        _w13.command = ShowGitLog    # commit_window.nml:157

        _w14.text = _bind(lambda _o: _tr('~B~ranches...'), yielding=True)    # commit_window.nml:158
        _w14.command = ShowGitBranches    # commit_window.nml:158

        _w16.text = _bind(lambda _o: _tr('C~l~ose'), yielding=True)    # commit_window.nml:160
        _w16.command = CloseWindow    # commit_window.nml:160

        self._navml_built(__class__)
