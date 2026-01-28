from compilador.analizador_lexico import lex
from compilador.analisis_sintactico import Parser
from compilador.analisis_semantico import validar_semantica
from compilador.codigo_intermedio import build_events
from compilador.optimizador import optimizar
from compilador.codigo_visual import run_visualizer

def compilar(ruta="musilang.txt"):
    code = open(ruta, encoding="utf-8").read()

    tokens = lex(code)
    ast = Parser(tokens).parse_program()

    validar_semantica(ast)

    tempo, eventos = build_events(ast)
    eventos = optimizar(eventos)

    print("✅ Compilación completa")
    run_visualizer(tempo, eventos)

if __name__ == "__main__":
    compilar()
