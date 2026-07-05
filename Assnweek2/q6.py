words = ["This", "is", "good", "is"]

frequency = {}
for word in words:
    word = word.lower()     # "This" and "this" count as the same word
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)