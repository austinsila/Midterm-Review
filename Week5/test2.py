class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author

    def get_title(self):
        return self.__title

    def set_title(self, title):
        self.__title = title


    def display_info(self):
        print(f"Book: {self.__title}, Author: {self.__author}")


        
book1 = Book("Odyssey", "Homer")
book2 = Book("Lego", "JJ")
book3 = Book("", "")

# print(book1.title, book1.author)
# print(book2.title) 

book1.display_info()
a = book1.get_title()
print(a)

book3.set_title("Minecraft")

book3.display_info()