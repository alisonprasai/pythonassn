books = {
    'Book1': 5,
    'Book2': 6,
    'Book3': 10,
}

book_name = input("Enter the name of the book you want: ")

# keep asking until the user gives a valid whole number
while True:
    copies_input = input("Enter the number of copies you want to buy: ")
    if copies_input.isdigit():
        copies = int(copies_input)
        break
    else:
        print("Invalid input. Please enter a whole number.")

if book_name in books:
    if books[book_name] >= copies:
        print("Available")
    else:
        print("few Available")
else:
    print("Unavailable")p