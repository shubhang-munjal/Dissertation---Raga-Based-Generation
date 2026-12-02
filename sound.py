# ==============================================================
#  sound.py  -  TURNS A MELODY INTO SOUND (no sound files needed)
#
#  Three instruments are made with maths:
#    1. MELODY  - a harmonium-like tone (a note + its overtones)
#    2. TABLA   - Teentaal, 16 beats, made from a bass drum + a ring drum
#    3. TANPURA - 4 strings plucked in a loop, with a shimmering buzz
#
#  They are mixed and saved as a WAV file. A MIDI file can also be
#  saved, to open in Logic Pro with real instrument sounds.
# ==============================================================

import wave
import numpy as np
from raga_data import NOTE_NUMBERS

SAMPLE_RATE = 44100          # numbers per second of sound
TEMPO_BPM = 100              # beats per minute
BEAT = 60.0 / TEMPO_BPM      # seconds in one beat

MELODY_VOLUME = 0.40         # <- change these to mix the loudness
TABLA_VOLUME = 0.30
DRONE_VOLUME = 0.12

CYCLE = 16                   # Teentaal has 16 beats
INTRO_BEATS = 16             # one cycle of tabla + tanpura before the melody
TAIL_BEATS = 4               # the last note keeps ringing for this long

# Teentaal: 4 + 4 + 4 + 4 beats.  Beat 1 is "sam" (the main beat).
TEENTAAL = ["Dha", "Dhin", "Dhin", "Dha",
            "Dha", "Dhin", "Dhin", "Dha",
            "Dha", "Tin", "Tin", "Ta",
            "Ta", "Dhin", "Dhin", "Dha"]

# How loud each drum is for each bol: (ring drum, bass drum)
BOLS = {
    "Dha":  (1.0, 1.0),
    "Dhin": (0.8, 0.7),
    "Tin":  (0.6, 0.0),     # open stroke: no bass
    "Ta":   (0.8, 0.0),     # open stroke: no bass
}


def note_to_hz(note):
    """Note name -> pitch in Hz. (A4 = 440 Hz)"""
    return 440.0 * 2 ** ((NOTE_NUMBERS[note] - 69) / 12.0)


def seconds_axis(seconds):
    return np.arange(int(seconds * SAMPLE_RATE)) / SAMPLE_RATE


def put(track, sound, start_seconds, volume=1.0):
    """Lays a short sound onto a long track at the given time."""
    start = int(start_seconds * SAMPLE_RATE)
    end = min(len(track), start + len(sound))
    if start < end:
        track[start:end] += sound[:end - start] * volume


# ---------------- melody ----------------
def harmonium_note(hz, seconds):
    t = seconds_axis(seconds)
    strengths = [1.0, 0.5, 0.35, 0.25, 0.15, 0.1]      # overtone loudness
    sound = np.zeros(len(t))
    for k in range(len(strengths)):
        sound += strengths[k] * np.sin(2 * np.pi * hz * (k + 1) * t)
    fade_in = np.minimum(1.0, t / 0.03)
    fade_out = np.minimum(1.0, (seconds - t) / 0.08)
    return sound * fade_in * fade_out / 3.0


# ---------------- tabla ----------------
def bass_drum(seconds=0.45):
    """Low 'boom' whose pitch slides down."""
    t = seconds_axis(seconds)
    pitch = 70 + 60 * np.exp(-t / 0.06)
    phase = 2 * np.pi * np.cumsum(pitch) / SAMPLE_RATE
    return np.sin(phase) * np.exp(-t / 0.15)


def ring_drum(seconds=0.35):
    """Clear ringing tone tuned to Sa, plus a tiny 'tick'."""
    t = seconds_axis(seconds)
    sa = note_to_hz('C4')
    ring = np.sin(2 * np.pi * sa * t) + 0.5 * np.sin(2 * np.pi * sa * 2 * t)
    tick = np.random.randn(len(t)) * np.exp(-t / 0.004)
    return (ring * np.exp(-t / 0.12) + 0.6 * tick) * 0.7


def play_bol(track, bol, start_seconds):
    ring_volume, bass_volume = BOLS[bol]
    put(track, ring_drum(), start_seconds, ring_volume)
    if bass_volume > 0:
        put(track, bass_drum(), start_seconds, bass_volume)


# ---------------- tanpura ----------------
def tanpura_pluck(hz, seconds=4.0):
    t = seconds_axis(seconds)
    sound = np.zeros(len(t))
    for k in range(1, 11):                          # overtone number 1..10
        strength = 1.0 / k
        dies_in = 4.5 / (1 + 0.25 * k)              # high overtones fade sooner
        grows = 1.0
        if k >= 4:
            grows = np.minimum(1.0, t / (0.25 + 0.04 * k))   # the "buzz" blooms
        sound += strength * grows * np.exp(-t / dies_in) * np.sin(2 * np.pi * hz * k * t)
    return sound * np.minimum(1.0, t / 0.01) * 0.5


# ---------------- put it all together ----------------
def make_wav(raga, melody, filename):
    n = len(melody)
    # The melody starts so that its LAST note lands on beat 1 (sam).
    first_beat = INTRO_BEATS + ((-(n - 1)) % CYCLE)
    last_beat = first_beat + n - 1
    total_seconds = (last_beat + TAIL_BEATS) * BEAT + 1.0
    size = int(total_seconds * SAMPLE_RATE)

    melody_track = np.zeros(size)
    for i in range(n):
        length = BEAT + 0.05
        if i == n - 1:
            length = TAIL_BEATS * BEAT
        put(melody_track, harmonium_note(note_to_hz(melody[i]), length),
            (first_beat + i) * BEAT)

    tabla_track = np.zeros(size)
    for beat in range(last_beat + 1):
        play_bol(tabla_track, TEENTAAL[beat % CYCLE], beat * BEAT)

    drone_track = np.zeros(size)
    plucks = 0
    time = 0.0
    while time < total_seconds:
        string = raga["drone"][plucks % 4]
        put(drone_track, tanpura_pluck(note_to_hz(string)), time)
        time += 2 * BEAT                            # one pluck every 2 beats
        plucks += 1

    mix = (MELODY_VOLUME * melody_track + TABLA_VOLUME * tabla_track
           + DRONE_VOLUME * drone_track)
    fade = int(1.0 * SAMPLE_RATE)                   # 1 second fade-out
    mix[-fade:] *= np.linspace(1.0, 0.0, fade)
    mix = mix / np.max(np.abs(mix)) * 0.9           # never louder than 90%

    data = (mix * 32767).astype(np.int16)
    with wave.open(filename, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SAMPLE_RATE)
        f.writeframes(data.tobytes())


def make_midi(raga, melody, filename):
    """Saves the melody (piano) and drone (violin) as a MIDI file."""
    from music21 import stream, note, instrument, tempo
    melody_part = stream.Part()
    melody_part.insert(0, instrument.Piano())
    melody_part.insert(0, tempo.MetronomeMark(number=TEMPO_BPM))
    for n in melody:
        melody_part.append(note.Note(n, quarterLength=1))
    drone_part = stream.Part()
    drone_part.insert(0, instrument.Violin())
    for i in range(0, len(melody), 2):
        drone_part.append(note.Note(raga["drone"][(i // 2) % 4], quarterLength=2))
    score = stream.Score()
    score.insert(0, melody_part)
    score.insert(0, drone_part)
    score.write('midi', fp=filename)
