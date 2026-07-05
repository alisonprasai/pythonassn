numbers = [3, 10, 7, 25, 12, 55, 8]

for num in numbers:
    if num > 50:
        break
    if num % 5 == 0:
        continue
    print(num)
    