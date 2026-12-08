# navml: generated
"""The merged surface of ``navigator_plugin_snake.snake_score.snake_score``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class SnakeScore(Model):
    id: int | None
    kind: str
    name: str
    value: int
    length: int
    speed: int
    seq: int
    def __init__(self, *, id: int | None = ..., kind: str = ..., name: str = ..., value: int = ..., length: int = ..., speed: int = ..., seq: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[SnakeScore]: ...
    @classmethod
    def query(cls) -> _Query[SnakeScore]: ...
    @classmethod
    def all(cls) -> list[SnakeScore]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> SnakeScore | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, kind: str = ..., name: str = ..., value: int = ..., length: int = ..., speed: int = ..., seq: int = ...) -> SnakeScore: ...
    @classmethod
    def upsert(cls, *, kind: str = ..., name: str = ..., value: int = ..., length: int = ..., speed: int = ..., seq: int = ...) -> SnakeScore: ...
