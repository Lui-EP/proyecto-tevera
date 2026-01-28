import pygame
import time
import numpy as np
from compilador.codigo_audio import NOTE_FREQ, SAMPLE_RATE, make_tone

W, H = 1100, 620
FPS = 60

LEFT_MARGIN = 90
TOP_MARGIN = 60
ROW_H = 60
NOTE_H = 36

PX_PER_SEC = 240  # escala: px por segundo (ajústalo si quieres más compacto)

NOTE_TO_ROW = {"DO": 6, "RE": 5, "MI": 4, "FA": 3, "SOL": 2, "LA": 1, "SI": 0}

def y_for(note: str) -> int:
    row = NOTE_TO_ROW[note]
    return TOP_MARGIN + row * ROW_H + (ROW_H - NOTE_H) // 2

def draw_grid(screen, font_small):
    # Líneas de la rejilla
    for note, row in NOTE_TO_ROW.items():
        y_mid = TOP_MARGIN + row * ROW_H + ROW_H // 2
        pygame.draw.line(screen, (35, 35, 35), (LEFT_MARGIN, y_mid), (W - 30, y_mid), 1)

        label = font_small.render(note, True, (220, 220, 220))
        screen.blit(label, (25, y_mid - 10))

    # Línea base (separador abajo)
    pygame.draw.line(screen, (35, 35, 35), (LEFT_MARGIN, TOP_MARGIN + 7 * ROW_H), (W - 30, TOP_MARGIN + 7 * ROW_H), 1)
def run_visualizer(tempo: float, events: list):
    pygame.init()
    pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=1)

    # Cache de sonidos por nota
    sound_cache = {}

    # Guardamos qué notas ya se tocaron (por su start time)
    played = set()

    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("MusiLang - Visualizador (Piano Roll)")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont("Arial", 22)
    font_small = pygame.font.SysFont("Arial", 18)

    song_len = 0.0
    if events:
        last = max(ev.start + ev.dur for ev in events)
        song_len = last

    start_time = time.perf_counter()
    running = True

    while running:
        clock.tick(FPS)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

        t = time.perf_counter() - start_time  # tiempo actual en segundos

        # Fondo
        screen.fill((12, 12, 16))

        # Header
        header = font.render(f"TEMPO {tempo}  |  t = {t:.2f}s  |  dur total ~ {song_len:.2f}s", True, (230, 230, 230))
        screen.blit(header, (LEFT_MARGIN, 18))

        # Grid
        draw_grid(screen, font_small)

        # Dibujar rectángulos por evento
        for ev in events:
            x = LEFT_MARGIN + int(ev.start * PX_PER_SEC)
            w = max(3, int(ev.dur * PX_PER_SEC))

            if ev.type == "NOTE":
                y = y_for(ev.note)
                rect = pygame.Rect(x, y, w, NOTE_H)

                # activo si playhead está dentro
                active = ev.start <= t < (ev.start + ev.dur)
                                # 🎵 SONIDO: tocar solo una vez cuando inicia
                if active and (ev.note, ev.start) not in played:
                    if ev.note not in sound_cache:
                        sound_cache[ev.note] = make_tone(
                            NOTE_FREQ[ev.note],
                            ev.dur
                        )

                    sound_cache[ev.note].play()
                    played.add((ev.note, ev.start))

                color = (90, 220, 255) if active else (85, 85, 150)

                pygame.draw.rect(screen, color, rect, border_radius=10)

            elif ev.type == "REST":
                # Opcional: dibujar rests abajo como barritas
                y = TOP_MARGIN + 7 * ROW_H + 12
                rect = pygame.Rect(x, y, w, 14)
                pygame.draw.rect(screen, (70, 70, 70), rect, border_radius=8)

        # Playhead (línea vertical que avanza)
        play_x = LEFT_MARGIN + int(t * PX_PER_SEC)
        pygame.draw.line(screen, (255, 80, 80), (play_x, 40), (play_x, H - 40), 3)

        pygame.display.flip()

        # Auto-cerrar cuando termine (opcional)
        if t > song_len + 6.0:
            running = False

    pygame.quit()
