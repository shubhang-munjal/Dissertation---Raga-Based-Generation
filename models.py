# ==============================================================
#  models.py  -  THE THREE MELODY MAKERS
#
#   MODEL 1  rule_based_melody   rules only
#   MODEL 2  markov_melody       probability only (learned from examples)
#   MODEL 3  hybrid_melody       rules decide what is ALLOWED,
#                                probability decides what is LIKELY
#
#  All melodies have the same length, so they are fair to compare.
# ==============================================================

import random
from rules import SA, allowed_next_notes, check_all_rules, all_pass

MELODY_LENGTH = 33     # 33 notes = 2 full cycles of Teentaal + the final Sa
MAX_TRIES = 50000
SMOOTHING = 0.1        # tiny chance for allowed notes the table never saw


# --------------------------------------------------------------
#  MODEL 2 : MARKOV  (probability)
# --------------------------------------------------------------
def train_markov(raga):
    """
    Learn from the example phrases which note follows which.
    Result looks like:  table['E4'] = {'D4': 5, 'G4': 2}
    meaning: after E4 we saw D4 five times and G4 twice.
    """
    phrases = [raga["aroha"], raga["avaroha"]] + raga["pakad"] + raga["examples"]
    table = {}
    for phrase in phrases:
        for i in range(len(phrase) - 1):
            now = phrase[i]
            nxt = phrase[i + 1]
            if now not in table:
                table[now] = {}
            table[now][nxt] = table[now].get(nxt, 0) + 1
    return table


def markov_melody(raga, table):
    """Start on Sa, then keep rolling weighted dice. No rules at all."""
    melody = [SA]
    while len(melody) < MELODY_LENGTH:
        now = melody[-1]
        if now not in table:
            melody.append(SA)          # dead end: go back home
        else:
            choices = list(table[now].keys())
            counts = list(table[now].values())
            melody.append(random.choices(choices, weights=counts)[0])
    return melody


def style_score(melody, table):
    """How typical is the melody? Average learned chance of its steps."""
    total = 0.0
    for i in range(len(melody) - 1):
        seen = table.get(melody[i], {})
        if len(seen) > 0:
            total += seen.get(melody[i + 1], 0) / sum(seen.values())
    return total / (len(melody) - 1)


# --------------------------------------------------------------
#  MODEL 1 and MODEL 3 share the same skeleton:
#       Sa -> pakad -> free notes -> pakad -> free notes -> Sa
#  The ONLY difference is HOW a free note is picked.
# --------------------------------------------------------------
def pick_random(raga, melody, table):
    """Model 1: any allowed note, all equally likely."""
    return random.choice(allowed_next_notes(raga, melody))


def pick_weighted(raga, melody, table):
    """Model 3: allowed notes only, but favour the ones seen often."""
    options = allowed_next_notes(raga, melody)
    seen = table.get(melody[-1], {})
    weights = [seen.get(n, 0) + SMOOTHING for n in options]
    return random.choices(options, weights=weights)[0]


def build_melody(raga, picker, table):
    """Builds one melody. Returns (melody, is_pakad) or None if stuck."""
    melody = [SA]
    is_pakad = [False]

    phrase1 = []
    phrase2 = []
    if len(raga["pakad"]) > 0:
        phrase1 = random.choice(raga["pakad"])
        phrase2 = random.choice(raga["pakad"])

    free_total = MELODY_LENGTH - 2 - len(phrase1) - len(phrase2)
    first_part = free_total // 2
    second_part = free_total - first_part

    # Sa, pakad
    for n in phrase1:
        melody.append(n)
        is_pakad.append(True)
    # free notes, picked one by one
    for i in range(first_part):
        if len(allowed_next_notes(raga, melody)) == 0:
            return None
        melody.append(picker(raga, melody, table))
        is_pakad.append(False)
    # pakad again
    for n in phrase2:
        melody.append(n)
        is_pakad.append(True)
    # more free notes
    for i in range(second_part):
        if len(allowed_next_notes(raga, melody)) == 0:
            return None
        melody.append(picker(raga, melody, table))
        is_pakad.append(False)
    # finish on Sa
    melody.append(SA)
    is_pakad.append(False)
    return melody, is_pakad


def generate_and_test(raga, picker, table):
    """Build melodies until one passes all 10 rules.
    Returns (melody, results, tries)."""
    for tries in range(1, MAX_TRIES + 1):
        built = build_melody(raga, picker, table)
        if built is None:
            continue
        melody, is_pakad = built
        results = check_all_rules(raga, melody, is_pakad)
        if all_pass(results):
            return melody, results, tries
    return None, None, MAX_TRIES


def rule_based_melody(raga):
    """MODEL 1"""
    return generate_and_test(raga, pick_random, None)


def hybrid_melody(raga, table):
    """MODEL 3"""
    return generate_and_test(raga, pick_weighted, table)
