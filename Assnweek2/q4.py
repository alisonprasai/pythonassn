words = ["apple", "banana", "apple", "orange", "banana", "banana"]

counts = {}
for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

duplicates = {}
for word, count in counts.items():
    if count > 1:
        duplicates[word] = count

print(duplicates)