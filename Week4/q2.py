def find_longest_word(file_path):
    with open(file_path, "r") as file:
        words = file.read().split()

    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

print(find_longest_word("a.txt"))