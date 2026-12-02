# ==============================================================
#  raga_data.py  -  THE RAGA RULEBOOK (facts only, no logic)
#
#  Each raga is a "box" of labelled facts:
#    aroha    = notes allowed when going UP
#    avaroha  = notes allowed when going DOWN
#    vadi     = the "king" note (must be played often)
#    samvadi  = the "queen" note (played fairly often)
#    pakad    = signature phrases that make the raga recognisable
#    examples = a few extra typical phrases (the Markov model learns
#               from these, plus the aroha, avaroha and pakad)
#    drone    = the 4 tanpura strings, in the order they are plucked
#
#  Sa is placed on C4 (middle C).  Small letters = komal (flat) notes.
#  Raga theory differs a little between teachers, so this is a
#  simplified model (no ornaments / gamakas).
#
#  TO ADD A RAGA: copy any box, change the facts, add its name to
#  the ALL_RAGAS list at the very bottom.
# ==============================================================

# Every note gets a number. Bigger number = higher sound.
NOTE_NUMBERS = {
    'C3': 48, 'F3': 53, 'G3': 55,
    'A3': 57, 'Bb3': 58, 'B3': 59,
    'C4': 60, 'Db4': 61, 'D4': 62, 'Eb4': 63, 'E4': 64, 'F4': 65,
    'F#4': 66, 'G4': 67, 'Ab4': 68, 'A4': 69, 'Bb4': 70, 'B4': 71,
    'C5': 72,
}

# Indian names for each note (small letters = komal / flat).
SWAR_NAMES = {
    'C3': 'Sa(low)', 'F3': 'Ma(low)', 'G3': 'Pa(low)',
    'A3': 'Dha(low)', 'Bb3': 'ni(low)', 'B3': 'Ni(low)',
    'C4': 'Sa', 'Db4': 're', 'D4': 'Re', 'Eb4': 'ga', 'E4': 'Ga',
    'F4': 'Ma', 'F#4': 'Ma#', 'G4': 'Pa', 'Ab4': 'dha', 'A4': 'Dha',
    'Bb4': 'ni', 'B4': 'Ni', 'C5': "Sa'",
}

# Tanpura strings. Most ragas: Pa-Sa-Sa-low Sa.  Malkauns has no Pa,
# so it uses Ma instead.
DRONE_PA = ['G3', 'C4', 'C4', 'C3']
DRONE_MA = ['F3', 'C4', 'C4', 'C3']

YAMAN = {
    "name": "Yaman",
    "time": "1st prahar of the night (6-9 PM)",
    "aroha": ['B3', 'D4', 'E4', 'F#4', 'G4', 'A4', 'B4', 'C5'],
    "avaroha": ['C5', 'B4', 'A4', 'G4', 'F#4', 'E4', 'D4', 'C4'],
    "vadi": ['E4'],
    "samvadi": ['B3', 'B4'],
    "pakad": [
        ['B3', 'D4', 'E4'],
        ['B3', 'D4', 'C4'],
    ],
    "examples": [
        ['C4', 'D4', 'E4'],
        ['E4', 'F#4', 'G4', 'A4', 'G4'],
        ['G4', 'F#4', 'E4', 'D4', 'C4'],
        ['E4', 'F#4', 'G4', 'F#4', 'E4', 'D4'],
        ['A4', 'B4', 'C5', 'B4', 'A4', 'G4'],
        ['D4', 'E4', 'F#4', 'E4', 'D4', 'C4'],
    ],
    "drone": DRONE_PA,
}

BHAIRAV = {
    "name": "Bhairav",
    "time": "1st prahar of the day (6-9 AM)",
    "aroha": ['C4', 'Db4', 'E4', 'F4', 'G4', 'Ab4', 'B4', 'C5'],
    "avaroha": ['C5', 'B4', 'Ab4', 'G4', 'F4', 'E4', 'Db4', 'C4'],
    "vadi": ['Ab4'],
    "samvadi": ['Db4'],
    "pakad": [
        ['Db4', 'Db4', 'C4'],
        ['Ab4', 'Ab4', 'G4'],
        ['E4', 'F4', 'Ab4', 'Ab4', 'G4'],
        ['E4', 'F4', 'Db4', 'Db4', 'C4'],
    ],
    "examples": [
        ['C4', 'Db4', 'E4', 'F4', 'G4'],
        ['G4', 'Ab4', 'G4', 'F4', 'E4'],
        ['E4', 'F4', 'G4', 'Ab4', 'G4'],
        ['Ab4', 'B4', 'C5', 'B4', 'Ab4', 'G4'],
        ['G4', 'F4', 'E4', 'Db4', 'C4'],
    ],
    "drone": DRONE_PA,
}

BHOOPALI = {
    "name": "Bhoopali",
    "time": "1st prahar of the night (6-9 PM)",
    "aroha": ['C4', 'D4', 'E4', 'G4', 'A4', 'C5'],
    "avaroha": ['C5', 'A4', 'G4', 'E4', 'D4', 'C4'],
    "vadi": ['E4'],
    "samvadi": ['A4'],
    "pakad": [
        ['E4', 'D4', 'E4'],
        ['G4', 'E4'],
        ['A4', 'G4'],
        ['C5', 'A4', 'G4', 'E4'],
        ['E4', 'D4', 'C4'],
    ],
    "examples": [
        ['C4', 'D4', 'E4', 'G4', 'E4'],
        ['E4', 'G4', 'A4', 'G4', 'E4', 'D4'],
        ['G4', 'A4', 'C5', 'A4', 'G4'],
        ['D4', 'E4', 'G4', 'E4', 'D4', 'C4'],
        ['A4', 'G4', 'E4', 'G4', 'E4', 'D4'],
    ],
    "drone": DRONE_PA,
}

BHEEMPALASI = {
    "name": "Bheempalasi",
    "time": "3rd prahar of the day (12-3 PM)",
    "aroha": ['Bb3', 'C4', 'Eb4', 'F4', 'G4', 'Bb4', 'C5'],
    "avaroha": ['C5', 'Bb4', 'A4', 'G4', 'F4', 'Eb4', 'D4', 'C4'],
    "vadi": ['F4'],
    "samvadi": ['C4', 'C5'],
    "pakad": [
        ['Bb3', 'C4', 'Eb4', 'F4', 'G4'],
        ['Bb4', 'A4', 'G4'],
        ['F4', 'Eb4', 'D4', 'C4'],
    ],
    "examples": [
        ['C4', 'Eb4', 'F4', 'G4', 'F4'],
        ['G4', 'F4', 'Eb4', 'D4', 'C4'],
        ['F4', 'G4', 'Bb4', 'C5', 'Bb4'],
        ['Bb4', 'A4', 'G4', 'F4', 'Eb4', 'D4', 'C4'],
        ['Bb3', 'C4', 'Eb4', 'F4', 'Eb4'],
    ],
    "drone": DRONE_PA,
}

KAFI = {
    "name": "Kafi",
    "time": "2nd prahar of the night (9 PM-12 AM)",
    "aroha": ['C4', 'D4', 'Eb4', 'F4', 'G4', 'A4', 'Bb4', 'C5'],
    "avaroha": ['C5', 'Bb4', 'A4', 'G4', 'F4', 'Eb4', 'D4', 'C4'],
    "vadi": ['G4'],
    "samvadi": ['C4', 'C5'],
    "pakad": [
        ['A4', 'G4', 'F4', 'G4', 'F4', 'G4', 'Eb4', 'D4'],
        ['D4', 'Eb4', 'F4', 'G4', 'D4', 'Eb4', 'D4'],
    ],
    "examples": [
        ['C4', 'D4', 'Eb4', 'F4', 'G4'],
        ['G4', 'A4', 'G4', 'F4', 'Eb4'],
        ['F4', 'G4', 'A4', 'Bb4', 'A4', 'G4'],
        ['Eb4', 'D4', 'C4'],
        ['D4', 'Eb4', 'F4', 'Eb4', 'D4', 'C4'],
    ],
    "drone": DRONE_PA,
}

BAGESHREE = {
    "name": "Bageshree",
    "time": "2nd prahar of the night (9 PM-12 AM)",
    "aroha": ['Bb3', 'C4', 'D4', 'Eb4', 'F4', 'A4', 'Bb4', 'C5'],
    "avaroha": ['C5', 'Bb4', 'A4', 'F4', 'G4', 'A4', 'F4', 'Eb4', 'D4', 'C4'],
    "vadi": ['F4'],
    "samvadi": ['C4', 'C5'],
    "pakad": [
        ['Bb3', 'C4', 'F4'],
        ['C4', 'Eb4', 'F4'],
        ['Eb4', 'D4', 'C4'],
        ['F4', 'A4', 'Bb4', 'A4'],
        ['F4', 'Eb4', 'D4', 'C4'],
    ],
    "examples": [
        ['C4', 'D4', 'Eb4', 'F4'],
        ['F4', 'A4', 'Bb4', 'A4', 'F4'],
        ['Bb4', 'A4', 'F4', 'Eb4', 'D4', 'C4'],
        ['Eb4', 'F4', 'A4', 'F4', 'Eb4'],
        ['A4', 'G4', 'F4', 'Eb4'],
    ],
    "drone": DRONE_PA,
}

MALKAUNS = {
    "name": "Malkauns",
    "time": "3rd prahar of the night (12-3 AM)",
    "aroha": ['C4', 'Eb4', 'F4', 'Ab4', 'Bb4', 'C5'],
    "avaroha": ['C5', 'Bb4', 'Ab4', 'F4', 'Eb4', 'C4'],
    "vadi": ['F4'],
    "samvadi": ['C4', 'C5'],
    "pakad": [
        ['C4', 'Eb4', 'F4'],
        ['F4', 'Eb4', 'C4'],
    ],
    "examples": [
        ['C4', 'Eb4', 'F4', 'Eb4', 'C4'],
        ['F4', 'Ab4', 'Bb4', 'Ab4', 'F4'],
        ['Bb4', 'C5', 'Bb4', 'Ab4', 'F4'],
        ['Eb4', 'F4', 'Ab4', 'F4', 'Eb4', 'C4'],
        ['Ab4', 'Bb4', 'C5', 'Bb4', 'Ab4'],
    ],
    "drone": DRONE_MA,
}

DURGA = {
    "name": "Durga",
    "time": "2nd prahar of the night (9 PM-12 AM)",
    "aroha": ['A3', 'C4', 'D4', 'F4', 'G4', 'A4', 'C5'],
    "avaroha": ['C5', 'A4', 'G4', 'A4', 'F4', 'D4', 'C4'],
    "vadi": ['F4'],
    "samvadi": ['C4', 'C5'],
    "pakad": [
        ['D4', 'D4', 'F4', 'D4'],
        ['A3', 'A3', 'C4'],
    ],
    "examples": [
        ['C4', 'D4', 'F4', 'G4', 'F4'],
        ['F4', 'G4', 'A4', 'G4', 'F4', 'D4'],
        ['G4', 'A4', 'C5', 'A4', 'G4'],
        ['D4', 'F4', 'G4', 'A4', 'G4'],
        ['A4', 'G4', 'F4', 'D4', 'C4'],
    ],
    "drone": DRONE_PA,
}

DES = {
    "name": "Des",
    "time": "2nd prahar of the night (9 PM-12 AM)",
    "aroha": ['C4', 'D4', 'F4', 'G4', 'B4', 'C5'],
    "avaroha": ['C5', 'Bb4', 'A4', 'G4', 'A4', 'F4', 'E4', 'D4', 'E4', 'B3', 'C4'],
    "vadi": ['D4'],
    "samvadi": ['G4'],
    "pakad": [
        ['D4', 'F4', 'G4', 'B4'],
        ['C5', 'Bb4', 'A4', 'G4'],
    ],
    "examples": [
        ['C4', 'D4', 'F4', 'G4'],
        ['G4', 'F4', 'E4', 'D4', 'C4'],
        ['C5', 'Bb4', 'A4', 'G4', 'F4'],
        ['F4', 'G4', 'F4', 'E4', 'D4'],
        ['D4', 'F4', 'E4', 'D4', 'C4'],
        ['A4', 'G4', 'F4', 'E4', 'D4'],
    ],
    "drone": DRONE_PA,
}

DARBARI_KANADA = {
    "name": "Darbari Kanada",
    "time": "3rd prahar of the night (12-3 AM)",
    "aroha": ['C4', 'D4', 'Eb4', 'F4', 'G4', 'Ab4', 'Bb4', 'C5'],
    "avaroha": ['C5', 'Ab4', 'Bb4', 'G4', 'F4', 'G4', 'Eb4', 'F4', 'D4', 'C4'],
    "vadi": ['D4'],
    "samvadi": ['G4'],
    "pakad": [
        ['C4', 'D4', 'Eb4'],
        ['F4', 'G4', 'Ab4', 'Bb4', 'G4'],
        ['F4', 'G4', 'Eb4', 'F4', 'D4', 'C4'],
    ],
    "examples": [
        ['C4', 'D4', 'Eb4', 'F4', 'G4'],
        ['G4', 'Ab4', 'Bb4', 'Ab4', 'G4'],
        ['F4', 'Eb4', 'D4', 'C4'],
        ['Eb4', 'F4', 'G4', 'F4', 'Eb4', 'D4'],
        ['Bb4', 'Ab4', 'G4', 'F4', 'Eb4'],
    ],
    "drone": DRONE_PA,
}

BASIC = {
    "name": "Basic Major Scale",
    "time": "any time",
    "aroha": ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5'],
    "avaroha": ['C5', 'B4', 'A4', 'G4', 'F4', 'E4', 'D4', 'C4'],
    "vadi": [],
    "samvadi": [],
    "pakad": [],
    "examples": [],
    "drone": DRONE_PA,
}

ALL_RAGAS = [YAMAN, BHAIRAV, BHOOPALI, BHEEMPALASI, KAFI, BAGESHREE, MALKAUNS, DURGA, DES, DARBARI_KANADA, BASIC]
