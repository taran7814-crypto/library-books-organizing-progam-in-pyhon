class library:
    def __init__(self):
        self.no_of_books=0
        self.books=[]
    
    def add_book(self,book_name):
        self.books.append(book_name)
        self.no_of_books+=1
        print(f"{book_name} is added successfully")

    def show_books(self):
        if self.no_of_books==0:
            print("Library is empty.")
        else:
            print("\nBooks in Library")
            for book in self.books:
                print("-",book)

    def get_no_of_books(self):
        return self.no_of_books

library=library()

n=int(input("Enter number of books to add:"))
for i in range(n):
    book=input(f"Enter book {i+1} name:")
    library.add_book(book)
    
# library.add_book("Python Programming")
# library.add_book("Data Structures")
# library.add_book("Machine Learning")

library.show_books()

print("\nTotal number of books:",library.get_no_of_books())