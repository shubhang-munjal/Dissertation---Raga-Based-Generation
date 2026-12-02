# ==============================================================
#  main.py  -  RUN THIS FILE:   python3 main.py
#
#   1 = one raga: all 3 models -> audio + MIDI + rule report
#   2 = all ragas: same thing for every raga
#   3 = experiment: 50 melodies per model per raga -> results CSV
#   0 = quit
#  Everything is saved in the folder "output".
# ==============================================================

import os
import csv
from raga_data import ALL_RAGAS
from rules import check_all_rules, count_passed, swar_text
import models
import sound

OUTPUT = "output"
HOW_MANY = 50                      # melodies per model per raga in the experiment


def file_name(raga):
    return raga["name"].lower().replace(" ", "_")


def show(title, melody, results, extra=""):
    print("\n--- " + title + " ---")
    print("Melody:", swar_text(melody))
    print("Rules passed:", count_passed(results), "/ 10  ", extra)
    for text, passed in results:
        print("   " + ("PASS  " if passed else "FAIL  ") + text)


def do_one_raga(raga):
    os.makedirs(OUTPUT, exist_ok=True)
    table = models.train_markov(raga)
    print("\n===== RAGA " + raga["name"].upper() + " =====")

    melody1, results1, tries1 = models.rule_based_melody(raga)
    show("MODEL 1: Rule-based", melody1, results1, "(tries: " + str(tries1) + ")")

    melody2 = models.markov_melody(raga, table)
    results2 = check_all_rules(raga, melody2)           # strict check
    show("MODEL 2: Markov", melody2, results2)

    melody3, results3, tries3 = models.hybrid_melody(raga, table)
    show("MODEL 3: Hybrid", melody3, results3, "(tries: " + str(tries3) + ")")

    for label, melody in [("rule", melody1), ("markov", melody2), ("hybrid", melody3)]:
        path = os.path.join(OUTPUT, file_name(raga) + "_" + label)
        sound.make_wav(raga, melody, path + ".wav")
        sound.make_midi(raga, melody, path + ".mid")
        print("saved", path + ".wav and .mid")


def do_experiment():
    os.makedirs(OUTPUT, exist_ok=True)
    rows = []
    print("\nAverage rules passed (out of 10) and style score,", HOW_MANY, "melodies each\n")
    print("{:<20}{:<10}{:>8}{:>8}".format("Raga", "Model", "Rules", "Style"))
    for raga in ALL_RAGAS:
        table = models.train_markov(raga)
        totals = {"Rule-based": [0, 0.0], "Markov": [0, 0.0], "Hybrid": [0, 0.0]}
        for i in range(HOW_MANY):
            m1 = models.rule_based_melody(raga)
            m2 = models.markov_melody(raga, table)
            m3 = models.hybrid_melody(raga, table)
            made = [("Rule-based", m1[0], m1[1]),
                    ("Markov", m2, check_all_rules(raga, m2)),
                    ("Hybrid", m3[0], m3[1])]
            for name, melody, results in made:
                totals[name][0] += count_passed(results)
                totals[name][1] += models.style_score(melody, table)
        for name in totals:
            rules_avg = round(totals[name][0] / HOW_MANY, 2)
            style_avg = round(totals[name][1] / HOW_MANY, 3)
            rows.append([raga["name"], name, rules_avg, style_avg])
            print("{:<20}{:<10}{:>8}{:>8}".format(raga["name"], name, rules_avg, style_avg))
    with open(os.path.join(OUTPUT, "objective_results.csv"), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["raga", "model", "avg_rules_passed_of_10", "avg_style_score"])
        writer.writerows(rows)
    print("\nSaved output/objective_results.csv")


def main():
    while True:
        print("\n===== RAGA MELODY GENERATOR (Teentaal) =====")
        print("1. One raga   (all 3 models, audio + MIDI)")
        print("2. All ragas  (takes a minute or two)")
        print("3. Experiment (saves a results table)")
        print("0. Quit")
        try:
            choice = input("Your choice: ").strip()
        except EOFError:
            break
        if choice == "1":
            for i in range(len(ALL_RAGAS)):
                print("  " + str(i + 1) + ". " + ALL_RAGAS[i]["name"])
            number = input("Raga number: ").strip()
            if number.isdigit() and 1 <= int(number) <= len(ALL_RAGAS):
                do_one_raga(ALL_RAGAS[int(number) - 1])
            else:
                print("Not a valid number.")
        elif choice == "2":
            for raga in ALL_RAGAS:
                do_one_raga(raga)
        elif choice == "3":
            do_experiment()
        elif choice == "0":
            break
        else:
            print("Please type 0, 1, 2 or 3.")


main()
