# navml: generated
"""Generated from ``log_window.nml``.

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
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navigator.widgets.manager.commands import Rescan    # log_window.nml:1
from navigator.widgets.shell.process_list import ProcessFilter    # log_window.nml:2
from navigator_plugin_git.branch_tree import BranchTree    # log_window.nml:3
from navigator_plugin_git.commands import GitShowAll, GitShowDiff, ShowGitBranches, ShowGitCommit    # log_window.nml:4
from navigator_plugin_git.commit_list import CommitList    # log_window.nml:5
from navigator_plugin_git.file_list import FileList    # log_window.nml:6
from navml.commands import CloseWindow    # log_window.nml:7
from navml.widgets.dialog.commands import SelectNext, SelectPrevious    # log_window.nml:8
from navml.widgets.dialog.label import Label    # log_window.nml:9
from navml.widgets.dialog.static_text import StaticText    # log_window.nml:10
from navml.widgets.menu.menu_item import MenuItem    # log_window.nml:11
from navml.widgets.menu.menu_line import MenuLine    # log_window.nml:12
from navml.widgets.menu.sub_menu import SubMenu    # log_window.nml:13
from navml.widgets.window import Window    # log_window.nml:14

__navml_component__ = "LogWindow"

__all__ = ["LogWindow"]


class LogWindow(Window, _Component):
    """Utilities > Git > Log: PyCharm's Git > Log tool window in a window of its own.

    The branches down the left (*All branches*, the one checked out, Local,
    Remote by remote, Tags); Enter on one shows its history.  The commits on
    the right, under a *Filter* line -- typing on the list goes there and keeps
    the commits whose subject, author or hash holds it -- each with the commit
    graph, its refs and its subject, then author, date and hash.  Under them the
    commit under the cursor: its hash, author, date and whole message, then the
    files it changed; Enter or F3 on one shows it side by side with its version
    before the commit.  Tab steps between the three lists.
    """

    #: The document this class was generated from.
    __navml_source__ = "log_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # log_window.nml:40
        'escape': CloseWindow,    # log_window.nml:41
        'ctrl+r': Rescan,    # log_window.nml:42
        'alt+r': Rescan,    # log_window.nml:43
        'ctrl+a': GitShowAll,    # log_window.nml:44
        'f3': GitShowDiff,    # log_window.nml:45
        'tab': SelectNext,    # log_window.nml:46
        'shift+tab': SelectPrevious,    # log_window.nml:47
    }

    #: The branches' column, and how many rows the details and the files take.
    tree_width: int = _reactive(24)    # log_window.nml:34

    #: The rows the commit's details take.
    details_height: int = _reactive(5)    # log_window.nml:36

    #: The rows its changed files take.
    files_height: int = _reactive(6)    # log_window.nml:38

    #: Ids, annotated so the hand-written half completes them.
    branches: BranchTree    # log_window.nml:61
    filter_caption: Label    # log_window.nml:70
    filter: ProcessFilter    # log_window.nml:79
    commits: CommitList    # log_window.nml:87
    details: StaticText    # log_window.nml:97
    files: FileList    # log_window.nml:106
    git_menu: SubMenu    # log_window.nml:116

    #: The commands this component handles itself.
    async def on_rescan(self, event: _Any) -> bool:    # log_window.nml:51
        """``Rescan``."""
        self.reload()
        return True

    async def on_git_show_all(self, event: _Any) -> bool:    # log_window.nml:52
        """``GitShowAll``."""
        self.show_ref('--all')
        return True

    async def on_git_show_diff(self, event: _Any) -> bool:    # log_window.nml:53
        """``GitShowDiff``."""
        self.spawn(self.show_diff())
        return True

    async def on_select_next(self, event: _Any) -> bool:    # log_window.nml:54
        """``SelectNext``."""
        self._step(1)
        return True

    async def on_select_previous(self, event: _Any) -> bool:    # log_window.nml:55
        """``SelectPrevious``."""
        self._step(-1)
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_branches_chosen(self, event: _Event) -> bool:    # log_window.nml:61
        """``branches`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_commits_chosen(self, event: _Event) -> bool:    # log_window.nml:87
        """``commits`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_commits_sort_chosen(self, event: _Event) -> bool:    # log_window.nml:87
        """``commits`` raised an event whose handler is ``on_sort_chosen``."""
        return False

    async def on_files_chosen(self, event: _Event) -> bool:    # log_window.nml:106
        """``files`` raised an event whose handler is ``on_chosen``."""
        return False

    async def on_files_sort_chosen(self, event: _Event) -> bool:    # log_window.nml:106
        """``files`` raised an event whose handler is ``on_sort_chosen``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.branches = BranchTree(parent=self)    # log_window.nml:60
        self.filter_caption = Label(parent=self)    # log_window.nml:69
        self.filter = ProcessFilter(parent=self)    # log_window.nml:78
        self.commits = CommitList(parent=self)    # log_window.nml:86
        self.details = StaticText(parent=self)    # log_window.nml:96
        self.files = FileList(parent=self)    # log_window.nml:105
        self.git_menu = SubMenu(parent=self)    # log_window.nml:115
        _w1 = MenuItem(parent=self.git_menu)    # log_window.nml:118
        _w2 = MenuItem(parent=self.git_menu)    # log_window.nml:119
        _w3 = MenuItem(parent=self.git_menu)    # log_window.nml:120
        _w4 = MenuLine(parent=self.git_menu)    # log_window.nml:122
        _w5 = MenuItem(parent=self.git_menu)    # log_window.nml:123
        _w6 = MenuItem(parent=self.git_menu)    # log_window.nml:124
        _w7 = MenuLine(parent=self.git_menu)    # log_window.nml:125
        _w8 = MenuItem(parent=self.git_menu)    # log_window.nml:126

        self.help_topic = 'plugin_git/README.md#the-log'    # log_window.nml:27
        self.title = _bind(lambda _o: _tr('Git log'), yielding=True)    # log_window.nml:28
        self.zoomed = True    # log_window.nml:29
        self.min_width = 60    # log_window.nml:30
        self.min_height = 18    # log_window.nml:31
        self.first_focus = _bind(lambda _o: self.commits)    # log_window.nml:57
        self.local_menu = _bind(lambda _o: self.git_menu)    # log_window.nml:58

        self.branches.framed = False    # log_window.nml:62
        self.branches.x = 1    # log_window.nml:63
        self.branches.width = _bind(lambda _o: self.tree_width)    # log_window.nml:64
        self.branches.y = 1    # log_window.nml:66
        self.branches.height = _bind(lambda _o: max(0, _o.parent.height - 2))    # log_window.nml:67
        self.branches.on_chosen = self.on_branches_chosen    # log_window.nml:61

        self.filter_caption.x = _bind(lambda _o: self.tree_width + 2)    # log_window.nml:71
        self.filter_caption.y = 1    # log_window.nml:72
        self.filter_caption.width = _bind(    # log_window.nml:73
            lambda _o: self.caption_width(_o.text) + 1
        )
        self.filter_caption.text = _bind(    # log_window.nml:74
            lambda _o: _tr('~F~ilter'),
            yielding=True,
        )
        self.filter_caption.link = _bind(lambda _o: self.filter)    # log_window.nml:75

        self.filter.y = 1    # log_window.nml:80
        self.filter.width = _bind(    # log_window.nml:81
            lambda _o: max(1, _o.parent.width - 2 - _o.x)
        )
        self.filter.tooltip = _bind(    # log_window.nml:84
            lambda _o: _tr('Show only the commits whose subject, author or hash holds this'),
            yielding=True,
        )
        self.filter.x = _bind(    # log_window.nml:83
            lambda _o: self.filter_caption.x + self.filter_caption.width
        )

        self.commits.framed = False    # log_window.nml:88
        self.commits.x = _bind(lambda _o: self.tree_width + 1)    # log_window.nml:90
        self.commits.width = _bind(lambda _o: max(0, _o.parent.width - _o.x))    # log_window.nml:91
        self.commits.y = 2    # log_window.nml:92
        self.commits.height = _bind(    # log_window.nml:93
            lambda _o: max(0, _o.parent.height - (self.details_height + self.files_height + 1) - 2)
        )
        self.commits.on_chosen = self.on_commits_chosen    # log_window.nml:87
        self.commits.on_sort_chosen = self.on_commits_sort_chosen    # log_window.nml:87

        self.details.wrap = True    # log_window.nml:98
        self.details.height = _bind(lambda _o: self.details_height)    # log_window.nml:99
        self.details.x = _bind(lambda _o: self.tree_width + 2)    # log_window.nml:101
        self.details.width = _bind(    # log_window.nml:102
            lambda _o: max(0, _o.parent.width - 1 - _o.x)
        )
        self.details.y = _bind(    # log_window.nml:103
            lambda _o: max(0, _o.parent.height - (self.files_height + 1) - _o.height)
        )

        self.files.framed = False    # log_window.nml:107
        self.files.height = _bind(lambda _o: self.files_height)    # log_window.nml:108
        self.files.x = _bind(lambda _o: self.tree_width + 1)    # log_window.nml:110
        self.files.width = _bind(lambda _o: max(0, _o.parent.width - _o.x))    # log_window.nml:111
        self.files.y = _bind(    # log_window.nml:112
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.files.on_chosen = self.on_files_chosen    # log_window.nml:106
        self.files.on_sort_chosen = self.on_files_sort_chosen    # log_window.nml:106

        self.git_menu.text = _bind(lambda _o: _tr('~G~it'), yielding=True)    # log_window.nml:115
        self.git_menu.after = 'File'    # log_window.nml:115
        self.git_menu.tooltip = _bind(    # log_window.nml:117
            lambda _o: _tr("The repository's history, branches and changes"),
            yielding=True,
        )

        _w1.text = _bind(lambda _o: _tr('~R~e-read'), yielding=True)    # log_window.nml:118
        _w1.command = Rescan    # log_window.nml:118
        _w1.key = 'Ctrl-R'    # log_window.nml:118

        _w2.text = _bind(lambda _o: _tr('~A~ll branches'), yielding=True)    # log_window.nml:119
        _w2.command = GitShowAll    # log_window.nml:119
        _w2.key = 'Ctrl-A'    # log_window.nml:119

        _w3.text = _bind(lambda _o: _tr('~D~iff'), yielding=True)    # log_window.nml:120
        _w3.command = GitShowDiff    # log_window.nml:120
        _w3.key = 'F3'    # log_window.nml:120
        _w3.tooltip = _bind(    # log_window.nml:121
            lambda _o: _tr('The file under the cursor beside its version before the commit'),
            yielding=True,
        )

        _w5.text = _bind(lambda _o: _tr('~C~ommit...'), yielding=True)    # log_window.nml:123
        _w5.command = ShowGitCommit    # log_window.nml:123

        _w6.text = _bind(lambda _o: _tr('~B~ranches...'), yielding=True)    # log_window.nml:124
        _w6.command = ShowGitBranches    # log_window.nml:124

        _w8.text = _bind(lambda _o: _tr('C~l~ose'), yielding=True)    # log_window.nml:126
        _w8.command = CloseWindow    # log_window.nml:126

        self._navml_built(__class__)
