# ==============================================================
#  rules.py  -  THE 10 RULES (every model is judged by these)
#
#   1. Starts on Sa (the home note)
#   2. Ends on Sa
#   3. Uses only notes of the raga
#   4. Going UP, lands only on aroha notes
#   5. Going DOWN, lands only on avaroha notes
#   6. No big jumps (at most 2 steps of the raga's own scale)
#   7. No note 3 times in a row
#   8. The vadi (king) appears at least 3 times
#   9. The samvadi (queen) appears at least 2 times
#  10. At least one signature phrase (pakad) is included
# ==============================================================

from raga_data import NOTE_NUMBERS, SWAR_NAMES

SA = 'C4'
MAX_JUMP = 2
MIN_VADI = 3
MIN_SAMVADI = 2


def raga_notes(raga):
    """All notes of the raga, lowest to highest."""
    notes = []
    for name in NOTE_NUMBERS:
        if name in raga["aroha"] or name in raga["avaroha"]:
            notes.append(name)
    return notes


def check_step(raga, first, second):
    """
    Looks at ONE step (first note -> second note).
    Returns "ok", or the kind of mistake: "note", "aroha", "avaroha", "leap".
    """
    notes = raga_notes(raga)
    if first not in notes or second not in notes:
        return "note"
    going_up = NOTE_NUMBERS[second] > NOTE_NUMBERS[first]
    going_down = NOTE_NUMBERS[second] < NOTE_NUMBERS[first]
    if going_up and second not in raga["aroha"]:
        return "aroha"
    if going_down and second not in raga["avaroha"]:
        return "avaroha"
    if abs(notes.index(first) - notes.index(second)) > MAX_JUMP:
        return "leap"
    return "ok"


def allowed_next_notes(raga, melody):
    """Which notes may we play next, given the melody so far?"""
    allowed = []
    for candidate in raga_notes(raga):
        if check_step(raga, melody[-1], candidate) != "ok":
            continue
        three_in_a_row = (len(melody) >= 2 and melody[-1] == candidate
                          and melody[-2] == candidate)
        if three_in_a_row:
            continue
        allowed.append(candidate)
    return allowed


def phrase_is_in(melody, phrase):
    for start in range(len(melody) - len(phrase) + 1):
        if melody[start:start + len(phrase)] == phrase:
            return True
    return False


def check_all_rules(raga, melody, is_pakad=None):
    """
    Tests a finished melody. Returns 10 pairs: (rule text, True/False).

    is_pakad = a True/False for every note: True means the note was
    copied from a signature phrase, so its step is trusted (not checked).
    Leave it out and EVERY step is checked (used for the Markov model).
    """
    if is_pakad is None:
        is_pakad = [False] * len(melody)

    # count the mistakes of each kind
    mistakes = {"note": 0, "aroha": 0, "avaroha": 0, "leap": 0}
    for i in range(1, len(melody)):
        if is_pakad[i] == False:
            result = check_step(raga, melody[i - 1], melody[i])
            if result != "ok":
                mistakes[result] += 1

    three_in_a_row = False
    for i in range(2, len(melody)):
        if melody[i] == melody[i - 1] == melody[i - 2]:
            three_in_a_row = True

    vadi_count = 0
    for n in melody:
        if n in raga["vadi"]:
            vadi_count += 1
    samvadi_count = 0
    for n in melody:
        if n in raga["samvadi"]:
            samvadi_count += 1

    has_pakad = False
    for phrase in raga["pakad"]:
        if phrase_is_in(melody, phrase):
            has_pakad = True

    # the baseline has no vadi / samvadi / pakad, so those rules pass
    no_vadi = len(raga["vadi"]) == 0
    no_samvadi = len(raga["samvadi"]) == 0
    no_pakad = len(raga["pakad"]) == 0

    return [
        ("1. Starts on Sa", melody[0] == SA),
        ("2. Ends on Sa", melody[-1] == SA),
        ("3. Only notes of the raga", mistakes["note"] == 0),
        ("4. Going up: only aroha notes", mistakes["aroha"] == 0),
        ("5. Going down: only avaroha notes", mistakes["avaroha"] == 0),
        ("6. No big jumps", mistakes["leap"] == 0),
        ("7. No note 3 times in a row", not three_in_a_row),
        ("8. Vadi at least 3 times", no_vadi or vadi_count >= MIN_VADI),
        ("9. Samvadi at least 2 times", no_samvadi or samvadi_count >= MIN_SAMVADI),
        ("10. Has a signature phrase", no_pakad or has_pakad),
    ]


def all_pass(results):
    for text, passed in results:
        if not passed:
            return False
    return True


def count_passed(results):
    total = 0
    for text, passed in results:
        if passed:
            total += 1
    return total


def swar_text(notes):
    """['C4', 'E4'] -> 'Sa Ga'"""
    return " ".join([SWAR_NAMES[n] for n in notes])
