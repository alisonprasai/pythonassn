class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def short_title(self):
        return self.title[:10]


book1 = Book("the great gatsby", "f. scott fitzgerald")
book2 = Book("to kill a mockingbird", "harper lee")
book3 = Book("pride and prejudice", "jane austen")

print(book1.short_title())
print(book2.short_title())
print(book3.short_title())