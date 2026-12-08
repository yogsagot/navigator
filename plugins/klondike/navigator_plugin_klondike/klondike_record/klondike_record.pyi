# navml: generated
"""The merged surface of ``navigator_plugin_klondike.klondike_record.klondike_record``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class KlondikeRecord(Model):
    id: int | None
    kind: str
    played: int
    won: int
    best: int
    fewest: int
    def __init__(self, *, id: int | None = ..., kind: str = ..., played: int = ..., won: int = ..., best: int = ..., fewest: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[KlondikeRecord]: ...
    @classmethod
    def query(cls) -> _Query[KlondikeRecord]: ...
    @classmethod
    def all(cls) -> list[KlondikeRecord]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> KlondikeRecord | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, kind: str = ..., played: int = ..., won: int = ..., best: int = ..., fewest: int = ...) -> KlondikeRecord: ...
    @classmethod
    def upsert(cls, *, kind: str = ..., played: int = ..., won: int = ..., best: int = ..., fewest: int = ...) -> KlondikeRecord: ...
