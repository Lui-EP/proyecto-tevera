import re
from dataclasses import dataclass
from typing import List
from compilador.controlador_errores import ErrorLexico

# ======== TOKEN ========

@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int


# ======== ESPECIFICACIÓN DE TOKENS ========

TOKEN_SPECS = [
    ("TEMPO", r"(TEMPO|TIEMPO|VELOCIDAD)\b"),
    ("REPITE", r"REPITE\b"),
    ("ACORDE", r"ACORDE\b"),
    ("PAUSA",  r"PAUSA\b"),

    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),

    ("NOTA",   r"(DO|RE|MI|FA|SOL|LA|SI)\b"),
    ("NUM",    r"\d+(\.\d+)?"),

    ("NEWLINE", r"\r?\n"),
    ("SKIP",    r"[ \t]+"),
    ("MISMATCH", r"."),
]

MASTER_RE = re.compile(
    "|".join(f"(?P<{name}>{pat})" for name, pat in TOKEN_SPECS),
    re.IGNORECASE
)


# ======== LEXER ========

def lex(code: str) -> List[Token]:
    tokens: List[Token] = []
    line = 1
    col = 1
    line_start = 0

    for m in MASTER_RE.finditer(code):
        kind = m.lastgroup
        value = m.group()
        start = m.start()

        if kind == "NEWLINE":
            line += 1
            line_start = m.end()
            col = 1
            continue

        elif kind == "SKIP":
            col = (m.end() - line_start) + 1
            continue

        elif kind == "MISMATCH":
            raise ErrorLexico(
                mensaje=f"Carácter ilegal '{value}'",
                linea=line,
                columna=col
)


        else:
            col = (start - line_start) + 1
            tokens.append(Token(kind, value, line, col))

    return tokens
