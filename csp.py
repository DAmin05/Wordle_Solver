from typing import List


def evaluate_guess(target, guess):
    #feedback for a guess against a target: 'g'=green, 'y'=yellow, 'b'= not in the target
    feedback = ['b'] * len(guess)
    remainder = list(target)

    #greens
    for i, ch in enumerate(guess):
        if ch == remainder[i]:
            feedback[i] = 'g'
            remainder[i] = None

    #yellows
    for i, ch in enumerate(guess):
        if feedback[i] == 'b' and ch in remainder:
            feedback[i] = 'y'
            remainder[remainder.index(ch)] = None

    return feedback


def filter_candidates(candidates, guess, feedback):
    #prune the candidate list to only those words that would produce the same feedback if they were the target for the given guess
    valid: List[str] = []
    for word in candidates:
        if evaluate_guess(word, guess) == feedback:
            valid.append(word)
    return valid
