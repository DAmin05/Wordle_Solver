import os

from loadingWords import *
from solver import *

# Load data files
BASE_DIR = os.path.dirname(__file__)
words = load_words()
#best_words = load_best_words()
solutions = load_solutions()
#solutions = words

counter = 0

# Prepare output
output_path = os.path.join(BASE_DIR, "results.txt")
with open(output_path, "w", encoding="utf-8") as f:
    for target in solutions:
        counter += 1
        print(counter , ". " , target)
        guesses = solve_one(target, words)
        # Check if guessed within allowed attempts
        if target in guesses:
            idx = guesses.index(target)  # zero-based index
            success = 1 if idx < MAX_GUESSES else 0
        else:
            success = 0
        f.write(f"{target},{success}\n")

print(f"Completed testing {len(solutions)} words. Results written to results.txt")
