class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Book: {self.title}, Author: {self.author}")


        
book1 = Book("Odyssey", "Homer")
book2 = Book("Lego", "JJ")

print(book1.title, book1.author)
print(book2.title)

book1.display_info()