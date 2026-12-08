# navml: generated
"""The merged surface of ``navigator_plugin_sudoku.saved_game.saved_game``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class SavedGame(Model):
    id: int | None
    givens: str
    solution: str
    values: str
    notes: str
    difficulty: str
    seconds: int
    hints: int
    def __init__(self, *, id: int | None = ..., givens: str = ..., solution: str = ..., values: str = ..., notes: str = ..., difficulty: str = ..., seconds: int = ..., hints: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[SavedGame]: ...
    @classmethod
    def query(cls) -> _Query[SavedGame]: ...
    @classmethod
    def all(cls) -> list[SavedGame]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> SavedGame | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, givens: str = ..., solution: str = ..., values: str = ..., notes: str = ..., difficulty: str = ..., seconds: int = ..., hints: int = ...) -> SavedGame: ...
    @classmethod
    def upsert(cls, *, givens: str = ..., solution: str = ..., values: str = ..., notes: str = ..., difficulty: str = ..., seconds: int = ..., hints: int = ...) -> SavedGame: ...
