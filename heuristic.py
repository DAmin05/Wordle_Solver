from typing import List, Dict

def compute_letter_frequencies(candidates):
    #computing frequency of each letter across the candidate word list
    #counting each letter once per word to encourage coverage
    freq: Dict[str, int] = {}
    for word in candidates:
        for letter in set(word):
            freq[letter] = freq.get(letter, 0) + 1
    return freq


def compute_letter_priors(candidates):
    #converting raw letter frequencies over a list of words into normalized probabilities
    freqs = compute_letter_frequencies(candidates)
    total = sum(freqs.values())
    if total == 0:
        return {}
    return {letter: count / total for letter, count in freqs.items()}


def pick_best_word(candidates):
    #picking the candidate word whose unique letters sum to the highestfrequency based on the candidate pool
    freqs = compute_letter_frequencies(candidates)
    # scoreubg each word by sum of its unique letters frequencies
    return max(candidates, key=lambda w: sum(freqs.get(ch, 0) for ch in set(w)))


def pick_best_candidate_solution(candidates, solutions):
    #picking the candidate word whose unique letters sum to the highest frequency when letter frequencies are 
    #computed only from the solution set
    sol_freqs = compute_letter_frequencies(solutions)
    return max(candidates, key=lambda w: sum(sol_freqs.get(ch, 0) for ch in set(w)))

