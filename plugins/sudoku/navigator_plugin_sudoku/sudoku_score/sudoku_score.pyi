# navml: generated
"""The merged surface of ``navigator_plugin_sudoku.sudoku_score.sudoku_score``."""

from typing import Any as _Any

from navkit.database import Query as _Query
from navkit.database import Model


class SudokuScore(Model):
    id: int | None
    kind: str
    name: str
    value: int
    seq: int
    def __init__(self, *, id: int | None = ..., kind: str = ..., name: str = ..., value: int = ..., seq: int = ...) -> None: ...
    @classmethod
    def where(cls, **conditions: _Any) -> _Query[SudokuScore]: ...
    @classmethod
    def query(cls) -> _Query[SudokuScore]: ...
    @classmethod
    def all(cls) -> list[SudokuScore]: ...
    @classmethod
    def get(cls, **conditions: _Any) -> SudokuScore | None: ...
    @classmethod
    def count(cls, **conditions: _Any) -> int: ...
    @classmethod
    def delete_where(cls, **conditions: _Any) -> int: ...
    @classmethod
    def create(cls, *, kind: str = ..., name: str = ..., value: int = ..., seq: int = ...) -> SudokuScore: ...
    @classmethod
    def upsert(cls, *, kind: str = ..., name: str = ..., value: int = ..., seq: int = ...) -> SudokuScore: ...
