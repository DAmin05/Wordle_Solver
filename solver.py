import random
from typing import List

from csp import *
from heuristic import *
from probabilistic import *

# --- Configuration -------------------------------------------------------
MAX_GUESSES         = 6
ENTROPY_THRESHOLD   = 200      # switch to single‑ply entropy
TWO_PLY_THRESHOLD   = 30       # switch to two‑ply lookahead
RESCUE_TURN         = 3        # zero-based: turn index 3 is 4th guess
RESCUE_POOL_THRESH  = 12       # if pool > this on RESCUE_TURN → rescue word
RESCUE_WORD         = "glyph"


def solve_one(target, full_list):
    guesses = []
    pool = full_list.copy()
    priors = initialize_priors(pool)

    for turn in range(MAX_GUESSES):
        # random choice for first guess
        if turn == 0:
            guess = random.choice(pool)

        elif turn == RESCUE_TURN and len(pool) > RESCUE_POOL_THRESH:
            guess = RESCUE_WORD

        elif len(pool) <= TWO_PLY_THRESHOLD:
            guess = pick_best_two_ply_candidate(pool, priors)

        elif len(pool) <= ENTROPY_THRESHOLD:
            guess = pick_best_entropy_candidate(pool, priors)

        else:
            guess = pick_best_word(pool)

        guesses.append(guess)
        feedback = evaluate_guess(target, guess)

        # stop if guess = target
        if feedback == ['g'] * len(guess):
            break

        #prune candidates and update priors
        pool = filter_candidates(pool, guess, feedback)
        priors = update_priors(priors, guess, feedback)

    return guesses
