from dataclasses import dataclass
from typing import Optional, List, Tuple
from compilador.nodos_ast import *

@dataclass
class Event:
    type: str                 # "NOTE" | "REST"
    note: Optional[str]       # nota o None si es REST
    start: float              # segundos
    dur: float                # segundos


def beats_a_segundos(beats: float, tempo_bpm: float) -> float:
    """
    Convierte beats -> segundos usando el tempo actual.
    1 beat dura 60/tempo segundos.
    """
    if tempo_bpm <= 0:
        raise ValueError("[Semántico] El TIEMPO debe ser mayor que 0")
    return (60.0 / tempo_bpm) * beats


def build_events(stmts: List[Stmt]) -> Tuple[float, List[Event]]:
    """
    Genera el código intermedio (IR) como lista de eventos en segundos.
    IMPORTANTE: las duraciones en el AST se interpretan como BEATS.
    """
    tempo = 120.0
    events: List[Event] = []
    t = 0.0

    def walk(lista: List[Stmt]):
        nonlocal t, tempo

        for s in lista:

            if isinstance(s, TempoStmt):
                tempo = float(s.bpm)

            elif isinstance(s, NoteStmt):
                dur_seg = beats_a_segundos(float(s.dur), tempo)
                events.append(Event("NOTE", s.note, t, dur_seg))
                t += dur_seg

            elif isinstance(s, RestStmt):
                dur_seg = beats_a_segundos(float(s.dur), tempo)
                events.append(Event("REST", None, t, dur_seg))
                t += dur_seg

            elif isinstance(s, ChordStmt):
                dur_seg = beats_a_segundos(float(s.dur), tempo)
                for n in s.notes:
                    events.append(Event("NOTE", n, t, dur_seg))
                t += dur_seg

            elif isinstance(s, RepeatStmt):
                for _ in range(int(s.times)):
                    walk(s.body)

            else:
                raise ValueError(f"[Semántico] Instrucción desconocida: {type(s).__name__}")

    walk(stmts)
    return tempo, events
