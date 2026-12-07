def is_pangram(sentence):
    letters = set(c for c in sentence.lower() if c.isalpha())
    return len(letters) == 26
