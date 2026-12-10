# navml: generated
"""Generated from ``project.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navigator.models.file_record import FileRecord    # project.nml:1

__navml_component__ = "Project"

__all__ = ["Project"]


class Project(FileRecord):    # project.nml:12
    """A folder opened as a project (File > Projects, a departure: DOS Navigator

    had no projects), newest first in File > Projects > List, as the File
    Edit History lists files -- pinned with Space, its order changed with
    Shift+Up/Down, deleted unless pinned.

    ``path`` is where the folder is as ``Location.parse`` reads it back: an
    absolute path on the disk, a URL on another drive.  ``data`` is what the
    window was when last left, as JSON (``navigator_plugin_projects.projects``):
    the tabs and their places, which was shown, the tree's width and branches.
    """

    #: The document this class was generated from.
    __navml_source__ = "project.nml"
    __table__ = "plugin_projects_project"
    __fields__ = (
        _Field("path", str, ''),    # project.nml:15
        _Field("pinned", bool, False),    # project.nml:17
        _Field("seq", int, 0),    # project.nml:19
        _Field("used", float, 0.0),    # project.nml:21
        _Field("data", str, ''),    # project.nml:23
    )
    __indexes__ = (
        _Index("by_path", ('path',), unique=True),    # project.nml:24
        _Index("by_seq", ('seq',)),    # project.nml:25
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "plugin_projects_project" ("id" INTEGER PRIMARY KEY, "path" TEXT NOT NULL DEFAULT \'\', "pinned" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0, "used" REAL NOT NULL DEFAULT 0.0, "data" TEXT NOT NULL DEFAULT \'\')',
        'CREATE UNIQUE INDEX "plugin_projects_project_by_path" ON "plugin_projects_project" ("path")',
        'CREATE INDEX "plugin_projects_project_by_seq" ON "plugin_projects_project" ("seq")',
    )
    __schema__ = "b548abccaee28381"

    id: int | None

    #: Where the folder is, as ``Location.parse`` reads it back.
    path: str    # project.nml:15

    #: A pinned project is never evicted or deleted.
    pinned: bool    # project.nml:17

    #: The order: larger is newer, and the list comes newest first.
    seq: int    # project.nml:19

    #: When it was last opened or left, by ``time.time()``.
    used: float    # project.nml:21

    #: What the window was when last left, as JSON.
    data: str    # project.nml:23
