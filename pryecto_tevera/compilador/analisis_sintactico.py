from typing import List, Optional
from compilador.analizador_lexico import Token
from compilador.nodos_ast import *
from compilador.controlador_errores import ErrorSintactico


# ======== PARSER (ANÁLISIS SINTÁCTICO) ========

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.i = 0

    def peek(self) -> Optional[Token]:
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def skip_newlines(self):
        while self.peek() and self.peek().type == "NEWLINE":
            self.i += 1

    def consume(self, expected_type: str) -> Token:
        tok = self.peek()
        if not tok or tok.type != expected_type:
            got = tok.type if tok else "EOF"
            linea = tok.line if tok else None
            columna = tok.col if tok else None
            raise ErrorSintactico(
                mensaje=f"Se esperaba {expected_type} pero llegó {got}",
                linea=linea,
                columna=columna
            )
        # ✅ IMPORTANTÍSIMO: avanzar
        self.i += 1
        return tok

    def parse_program(self):
        stmts = []
        self.skip_newlines()

        while self.peek() is not None:
            self.skip_newlines()
            if self.peek() is None:
                break
            stmts.append(self.parse_stmt())
            self.skip_newlines()

        return stmts

    def parse_stmt(self) -> Stmt:
        self.skip_newlines()
        tok = self.peek()

        if tok is None:
            raise ErrorSintactico("Fin inesperado")

        # REPITE
        if tok.type == "REPITE":
            self.consume("REPITE")
            n = int(self.consume("NUM").value)

            self.skip_newlines()
            self.consume("LBRACE")

            body = []
            self.skip_newlines()

            while self.peek() and self.peek().type != "RBRACE":
                body.append(self.parse_stmt())
                self.skip_newlines()

            self.consume("RBRACE")
            return RepeatStmt(n, body)

        # TEMPO / TIEMPO / VELOCIDAD (todos llegan como token TEMPO)
        if tok.type == "TEMPO":
            self.consume("TEMPO")
            bpm = float(self.consume("NUM").value)
            return TempoStmt(bpm)

        # PAUSA
        if tok.type == "PAUSA":
            self.consume("PAUSA")
            dur = float(self.consume("NUM").value)
            return RestStmt(dur)

        # ACORDE
        if tok.type == "ACORDE":
            self.consume("ACORDE")
            n1 = self.consume("NOTA").value
            n2 = self.consume("NOTA").value
            n3 = self.consume("NOTA").value
            dur = float(self.consume("NUM").value)
            return ChordStmt([n1, n2, n3], dur)

        # NOTA
        if tok.type == "NOTA":
            note = self.consume("NOTA").value
            dur = float(self.consume("NUM").value)
            return NoteStmt(note, dur)

        # Si llega aquí, es un token que no inicia instrucción
        raise ErrorSintactico(
            mensaje=f"Token inesperado: {tok.type}",
            linea=tok.line,
            columna=tok.col
        )
