def filter_even_length_words(words):
    return list(filter(lambda w: len(w) % 2 == 0, words))

print(filter_even_length_words(["hello", "hi"]))