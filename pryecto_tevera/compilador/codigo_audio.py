import numpy as np
import pygame

# Frecuencias de notas (octava base, simple)
NOTE_FREQ = {
    "DO": 261.63,
    "RE": 293.66,
    "MI": 329.63,
    "FA": 349.23,
    "SOL": 392.00,
    "LA": 440.00,
    "SI": 493.88,
}

SAMPLE_RATE = 44100

# Cache: (nota, dur_redondeada) -> Sound
_SOUND_CACHE: dict[tuple[str, float], pygame.mixer.Sound] = {}


def init_audio():
    """
    Inicializa pygame mixer en ESTÉREO (2 canales).
    Importante: si vas a generar audio 2D (stereo), channels debe ser 2.
    """
    if not pygame.mixer.get_init():
        pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=2)


def make_tone(freq: float, duration: float, volume: float = 0.25) -> pygame.mixer.Sound:
    """
    Genera un tono como seno y lo convierte a Sound (stereo).
    """
    n = int(SAMPLE_RATE * duration)
    if n <= 0:
        n = 1

    t = np.linspace(0, duration, n, endpoint=False)
    wave = np.sin(2 * np.pi * freq * t)

    # int16 mono
    audio = (wave * (2**15 - 1) * volume).astype(np.int16)

    # mono -> stereo (2D array: [N, 2])
    stereo = np.column_stack((audio, audio))
    return pygame.sndarray.make_sound(stereo)


def get_sound(note: str, duration: float) -> pygame.mixer.Sound:
    """
    Devuelve un Sound cacheado por nota y duración.
    """
    init_audio()

    dur_key = round(float(duration), 3)  # cache estable
    key = (note, dur_key)

    snd = _SOUND_CACHE.get(key)
    if snd is None:
        freq = NOTE_FREQ[note]
        snd = make_tone(freq, dur_key)
        _SOUND_CACHE[key] = snd

    return snd


def play_note(note: str, duration: float):
    """
    Helper por si lo quieres usar directo.
    """
    get_sound(note, duration).play()
