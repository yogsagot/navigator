# navml: generated
"""The merged surface of ``navigator_plugin_fifteen.fifteen_score.fifteen_score``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class FifteenScore(Model):
    id: int | None
    kind: str
    name: str
    value: int
    seconds: int
    seq: int
    def __init__(self, *, id: int | None = ..., kind: str = ..., name: str = ..., value: int = ..., seconds: int = ..., seq: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[FifteenScore]: ...
    @classmethod
    def query(cls) -> _Query[FifteenScore]: ...
    @classmethod
    def all(cls) -> list[FifteenScore]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> FifteenScore | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, kind: str = ..., name: str = ..., value: int = ..., seconds: int = ..., seq: int = ...) -> FifteenScore: ...
    @classmethod
    def upsert(cls, *, kind: str = ..., name: str = ..., value: int = ..., seconds: int = ..., seq: int = ...) -> FifteenScore: ...
