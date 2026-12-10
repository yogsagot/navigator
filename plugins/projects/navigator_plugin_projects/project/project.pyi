# navml: generated
"""The merged surface of ``navigator_plugin_projects.project.project``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navigator.models.file_record import FileRecord


class Project(FileRecord):
    id: int | None
    path: str
    pinned: bool
    seq: int
    used: float
    data: str
    def __init__(self, *, id: int | None = ..., path: str = ..., pinned: bool = ..., seq: int = ..., used: float = ..., data: str = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[Project]: ...
    @classmethod
    def query(cls) -> _Query[Project]: ...
    @classmethod
    def all(cls) -> list[Project]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> Project | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, path: str = ..., pinned: bool = ..., seq: int = ..., used: float = ..., data: str = ...) -> Project: ...
    @classmethod
    def upsert(cls, *, path: str = ..., pinned: bool = ..., seq: int = ..., used: float = ..., data: str = ...) -> Project: ...
