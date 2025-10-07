import math
from typing import Dict, List, Tuple
from csp import *

# weight between entropy vs. cluster size in hybrid score (0 ≤ ALPHA ≤ 1)
ALPHA = 0.7


def initialize_priors(candidates):
    #uniform prior over solution candidates
    if not candidates:
        return {}
    p0 = 1.0 / len(candidates)
    return {w: p0 for w in candidates}


def entropy(distribution):
    # Shannon entropy, base 2, of a probability distribution.
    h = 0.0
    for p in distribution.values():
        if p > 0:
            h -= p * math.log2(p)
    return h


def update_priors(priors , guess ,feedback):
    #Updating using Bayesian probability, keeping only candidates matching the feedback
    #if no candidates left, returning uniform over original priors keys
    new_pr = {}
    for w, p in priors.items():
        if evaluate_guess(w, guess) == feedback:
            new_pr[w] = p
    total = sum(new_pr.values())
    if total <= 0:
        return initialize_priors(list(priors.keys()))
    for w in new_pr:
        new_pr[w] /= total
    return new_pr


def feedback_key(feedback):
    #converting feedback list hashable as a tuple
    return tuple(feedback)


def feedback_distribution(candidates, priors, guess):
    #probability distribution over feedback patterns for a guess
    dist: Dict[Tuple[str, ...], float] = {}
    for w, p in priors.items():
        fb = feedback_key(evaluate_guess(w, guess))
        dist[fb] = dist.get(fb, 0.0) + p
    return dist


def expected_entropy(candidates, priors, guess):
    dist = feedback_distribution(candidates, priors, guess)
    exp_h = 0.0
    for fb, p_fb in dist.items():
        # posterior priors for the feedback
        post = {}
        for w in candidates:
            if feedback_key(evaluate_guess(w, guess)) == fb:
                post[w] = priors[w]
        total = sum(post.values())
        if total <= 0:
            continue
        for w in post:
            post[w] /= total
        exp_h += p_fb * entropy(post)
    return exp_h


def max_cluster_size(candidates, guess):
    #Worstcase remaining pool size after guess, largest feedback cluster
    cluster_counts: Dict[Tuple[str, ...], int] = {}
    for w in candidates:
        fb = feedback_key(evaluate_guess(w, guess))
        cluster_counts[fb] = cluster_counts.get(fb, 0) + 1
    return max(cluster_counts.values()) if cluster_counts else 0


def pick_best_entropy_candidate(candidates, priors):
    #picking the guess minimizing a hybrid cost, lower cost is better.:
    #cost = ALPHA * expected_entropy + (1-ALPHA) * (max_cluster_size / N)
    best_guess = candidates[0]
    best_cost = float('inf')
    N = len(candidates)
    for guess in candidates:
        exp_h = expected_entropy(candidates, priors, guess)
        cluster = max_cluster_size(candidates, guess)
        cost = ALPHA * exp_h + (1 - ALPHA) * (cluster / N)
        if cost < best_cost:
            best_cost = cost
            best_guess = guess
    return best_guess


def pick_best_two_ply_candidate(candidates, priors):
    #two‑ply look‑ahead chooses a first guess by simulating one move deeper
	#1.	for every candidate first guess, consider every possible feedback pattern
	#2.	for each pattern, pick the best second guess and compute its expected posterior entropy
	#3.	average those entropies over all feedback patterns to get the first‑guess’s two‑ply expected entropy
	#4.	select the first guess with the lowest two‑ply expected entropy, breaking ties with the max‑cluster hybrid rule

    best_guess = candidates[0]
    best_score = float('inf')
    N = len(candidates)
    base_dist_func = feedback_distribution

    for guess in candidates:
        dist = base_dist_func(candidates, priors, guess)
        exp2_h = 0.0
        for fb, p_fb in dist.items():
            # posterior priors for feedback fb
            post = {}
            for w in candidates:
                if feedback_key(evaluate_guess(w, guess)) == fb:
                    post[w] = priors[w]
            total = sum(post.values())
            if total <= 0:
                continue
            for w in post:
                post[w] /= total
            # best second‐ply entropy
            second_guess = pick_best_entropy_candidate(list(post.keys()), post)
            exp2_h += p_fb * expected_entropy(list(post.keys()), post, second_guess)
        cluster = max_cluster_size(candidates, guess)
        cost = ALPHA * exp2_h + (1 - ALPHA) * (cluster / N)
        if cost < best_score:
            best_score = cost
            best_guess = guess
    return best_guess
