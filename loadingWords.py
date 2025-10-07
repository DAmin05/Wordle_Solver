import os

words_file = os.path.join(os.path.dirname(__file__), "words.txt") #words to make sure the word guess is valid
solutions_file = os.path.join(os.path.dirname(__file__), "solutions.txt") # words that Wordle use as target

#load all the words in words_file and solutions_file into a list
def load_words():
    with open(words_file, "r", encoding="utf-8") as fh:
        return [w.strip().lower() for w in fh if len(w.strip()) == 5]

def load_solutions():
    with open(solutions_file, "r", encoding="utf-8") as fh:
        return [w.strip().lower() for w in fh if len(w.strip()) == 5]
