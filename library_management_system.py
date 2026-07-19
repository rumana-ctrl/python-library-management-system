class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")


class Member(Person):
    def __init__(self, name, age, member_id):
        super().__init__(name, age)
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)

    def display_info(self):
        print(f"Member ID : {self.member_id}")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Borrowed Books : {len(self.borrowed_books)}")


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = True

    @property
    def available(self):
        return self.__available

    @available.setter
    def available(self, status):
        self.__available = status

    def display_book(self):
        status = "Available" if self.__available else "Borrowed"
        print(f"ISBN: {self.isbn}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, title, author, isbn):
        if not title.strip():
            raise ValueError("Book title cannot be empty.")
        if not author.strip():
            raise ValueError("Author name cannot be empty.")
        if not isbn.strip():
            raise ValueError("ISBN cannot be empty.")
        if isbn in self.books:
            raise ValueError("ISBN already exists.")
        
        self.books[isbn] = Book(title, author, isbn)
        print("Book added successfully!")

    def register_member(self, member_id, name, age):
        if not member_id.strip():
            raise ValueError("Member ID cannot be empty.")
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if age <= 0:
            raise ValueError("Age must be greater than 0.")
        if member_id in self.members:
            raise ValueError("Member ID already exists.")
        
        self.members[member_id] = Member(name, age, member_id)
        print("Member registered successfully!")

    def borrow_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found.")
            return
        if isbn not in self.books:
            print("Book not found.")
            return
        
        member = self.members[member_id]
        book = self.books[isbn]
        
        if not book.available:
            print("Sorry! This book is currently unavailable.")
            return
        if book in member.borrowed_books:
            print("Member has already borrowed this book.")
            return
            
        book.available = False
        member.borrow_book(book)
        print("Book borrowed successfully.")

    def return_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found.")
            return
        if isbn not in self.books:
            print("Book not found.")
            return
            
        member = self.members[member_id]
        book = self.books[isbn]
        
        if book not in member.borrowed_books:
            print("This book is not borrowed by this member.")
            return
            
        book.available = True
        member.return_book(book)
        print("Book returned successfully.")

    def show_books(self):
        if not self.books:
            print("No books available.")
            return
        print("BOOK LIST")
        for book in self.books.values():
            book.display_book()

    def show_members(self):
        if not self.members:
            print("No members registered.")
            return
        print("MEMBER LIST")
        for member in self.members.values():
            member.display_info()

    def search_book(self, title):
        found = False
        for book in self.books.values():
            if book.title.lower() == title.lower():
                if not found:
                    print("Book Found!")
                    found = True
                book.display_book()
        if not found:
            print("Book not found.")


def main():
    library = Library()
    while True:
        print("\n======= LIBRARY MANAGEMENT SYSTEM =======")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show All Books")
        print("6. Show All Members")
        print("7. Search Book")
        print("8. Exit")
        
        try:
            choice = input("Enter your choice: ").strip()
            if not choice:
                raise ValueError("Choice cannot be empty.")
            
            if choice == '1':
                print("Add New Book")
                title = input("Enter Book Title: ")
                author = input("Enter Author : ")
                isbn = input("Enter ISBN : ")
                library.add_book(title, author, isbn)
                
            elif choice == '2':
                print("----- Register Member")
                member_id = input("Enter Member ID: ")
                name = input("Enter Name : ")
                age_input = input("Enter Age : ")
                if not age_input.strip():
                    raise ValueError("Age cannot be empty.")
                try:
                    age = int(age_input)
                except ValueError:
                    raise ValueError("Age must be a valid integer.")
                library.register_member(member_id, name, age)
                
            elif choice == '3':
                print("------ Borrow Book")
                member_id = input("Enter Member ID: ")
                isbn = input("Enter Book ISBN: ")
                library.borrow_book(member_id, isbn)
                
            elif choice == '4':
                print("Return Book")
                member_id = input("Enter Member ID: ")
                isbn = input("Enter Book ISBN: ")
                library.return_book(member_id, isbn)
                
            elif choice == '5':
                library.show_books()
                
            elif choice == '6':
                library.show_members()
                
            elif choice == '7':
                print("Search Book")
                title = input("Enter Book Title: ")
                library.search_book(title)
                
            elif choice == '8':
                print("Thank you for using Library Management System.")
                print("Goodbye!")
                break
            else:
                print("Error: Invalid menu choice.")
                
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: An unexpected error occurred: {e}")
            
        input("Press Enter to continue...")


if __name__ == '__main__':
    main()