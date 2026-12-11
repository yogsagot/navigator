# navml: generated
"""The merged surface of ``navigator_plugin_api.history_entry.history_entry``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class HistoryEntry(Model):
    id: int | None
    sent: float
    collection: str
    path: str
    name: str
    method: str
    url: str
    request: str
    status: int
    reason: str
    elapsed: float
    headers: str
    body: bytes
    def __init__(self, *, id: int | None = ..., sent: float = ..., collection: str = ..., path: str = ..., name: str = ..., method: str = ..., url: str = ..., request: str = ..., status: int = ..., reason: str = ..., elapsed: float = ..., headers: str = ..., body: bytes = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[HistoryEntry]: ...
    @classmethod
    def query(cls) -> _Query[HistoryEntry]: ...
    @classmethod
    def all(cls) -> list[HistoryEntry]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> HistoryEntry | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, sent: float = ..., collection: str = ..., path: str = ..., name: str = ..., method: str = ..., url: str = ..., request: str = ..., status: int = ..., reason: str = ..., elapsed: float = ..., headers: str = ..., body: bytes = ...) -> HistoryEntry: ...
    @classmethod
    def upsert(cls, *, sent: float = ..., collection: str = ..., path: str = ..., name: str = ..., method: str = ..., url: str = ..., request: str = ..., status: int = ..., reason: str = ..., elapsed: float = ..., headers: str = ..., body: bytes = ...) -> HistoryEntry: ...
