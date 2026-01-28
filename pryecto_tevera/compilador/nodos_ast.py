from dataclasses import dataclass
from typing import List, Union

# ======== NODOS AST (Árbol Sintáctico Abstracto) ========

@dataclass
class TempoStmt:
    bpm: float

@dataclass
class NoteStmt:
    note: str
    dur: float

@dataclass
class RestStmt:
    dur: float

@dataclass
class RepeatStmt:
    times: int
    body: List["Stmt"]

@dataclass
class ChordStmt:
    notes: List[str]
    dur: float


Stmt = Union[TempoStmt, NoteStmt, RestStmt, RepeatStmt, ChordStmt]
