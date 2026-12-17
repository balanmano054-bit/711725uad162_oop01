from book import Book

b = Book("Fluent Python", "Luciano Ramalho", 2)
print(b.describe())
b.borrow()
print(b.describe())