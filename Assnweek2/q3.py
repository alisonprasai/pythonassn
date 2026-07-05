sentence = input("Enter a sentence: ")
words = sentence.split()

for i in range(len(words)):
    if i % 2 == 1:          # 2nd, 4th, 6th word... (index 1, 3, 5)
        words[i] = words[i][::-1]

result = " ".join(words)
print(result)