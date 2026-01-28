from compilador.nodos_ast import *
from compilador.controlador_errores import ErrorSemantico

# ======== ANÁLISIS SEMÁNTICO ========

def validar_semantica(stmts):
    for s in stmts:

        # TIEMPO/TEMPO
        if isinstance(s, TempoStmt):
            if float(s.bpm) <= 0:
                raise ErrorSemantico("El TIEMPO/TEMPO debe ser mayor que 0")

        # NOTA
        elif isinstance(s, NoteStmt):
            if float(s.dur) <= 0:
                raise ErrorSemantico("Duración inválida en NOTA: debe ser mayor que 0")

        # PAUSA
        elif isinstance(s, RestStmt):
            if float(s.dur) <= 0:
                raise ErrorSemantico("Duración inválida en PAUSA: debe ser mayor que 0")

        # ACORDE
        elif isinstance(s, ChordStmt):
            if len(s.notes) != 3:
                raise ErrorSemantico("Un ACORDE debe tener exactamente 3 notas")
            if float(s.dur) <= 0:
                raise ErrorSemantico("Duración inválida en ACORDE: debe ser mayor que 0")

        # REPITE
        elif isinstance(s, RepeatStmt):
            if int(s.times) <= 0:
                raise ErrorSemantico("REPITE debe ser un número entero mayor que 0")
            validar_semantica(s.body)

        else:
            # Por si aparece un nodo desconocido
            raise ErrorSemantico(f"Instrucción desconocida: {type(s).__name__}")
