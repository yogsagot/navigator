# navml: generated
"""The merged surface of ``navigator_plugin_reversi.reversi_record.reversi_record``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class ReversiRecord(Model):
    id: int | None
    kind: str
    wins: int
    losses: int
    draws: int
    def __init__(self, *, id: int | None = ..., kind: str = ..., wins: int = ..., losses: int = ..., draws: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[ReversiRecord]: ...
    @classmethod
    def query(cls) -> _Query[ReversiRecord]: ...
    @classmethod
    def all(cls) -> list[ReversiRecord]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> ReversiRecord | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, kind: str = ..., wins: int = ..., losses: int = ..., draws: int = ...) -> ReversiRecord: ...
    @classmethod
    def upsert(cls, *, kind: str = ..., wins: int = ..., losses: int = ..., draws: int = ...) -> ReversiRecord: ...
