from dataclasses import dataclass
from typing import Optional


@dataclass
class ErrorCompilador(Exception):
    fase: str
    mensaje: str
    linea: Optional[int] = None
    columna: Optional[int] = None
    detalle: Optional[str] = None

    def __str__(self) -> str:
        loc = ""
        if self.linea is not None and self.columna is not None:
            loc = f" (línea {self.linea}, columna {self.columna})"
        elif self.linea is not None:
            loc = f" (línea {self.linea})"

        extra = f"\nDetalle: {self.detalle}" if self.detalle else ""
        return f"[{self.fase}] {self.mensaje}{loc}{extra}"


class ErrorLexico(ErrorCompilador):
    def __init__(self, mensaje: str, linea: int, columna: int, detalle: str = None):
        super().__init__("LÉXICO", mensaje, linea, columna, detalle)


class ErrorSintactico(ErrorCompilador):
    def __init__(self, mensaje: str, linea: int = None, columna: int = None, detalle: str = None):
        super().__init__("SINTÁCTICO", mensaje, linea, columna, detalle)


class ErrorSemantico(ErrorCompilador):
    def __init__(self, mensaje: str, linea: int = None, columna: int = None, detalle: str = None):
        super().__init__("SEMÁNTICO", mensaje, linea, columna, detalle)


class ErrorIntermedio(ErrorCompilador):
    def __init__(self, mensaje: str, detalle: str = None):
        super().__init__("CÓDIGO INTERMEDIO", mensaje, None, None, detalle)


class ErrorGeneracionCodigo(ErrorCompilador):
    def __init__(self, mensaje: str, detalle: str = None):
        super().__init__("CÓDIGO GENERADO", mensaje, None, None, detalle)
