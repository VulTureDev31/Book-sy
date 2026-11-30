# BOOKSY - LIBRARY MANAGEMENT SYSTEM

class Library:

    def __init__(self):

        # Initialise empty inventory
        self.inventory = {}

        # Track book availability
        self.availability = {}

    # Add a new genre
    def add_genre(self):

        genre = input("Enter genre name: ").strip().title()

        if not genre:
            print("Genre name cannot be empty.")

        elif genre in self.inventory:
            print("Genre already exists.")

        else:
            self.inventory[genre] = {}
            print("Genre added successfully!")

    # Find a book across all genres
    def find_book(self, book_id):

        for genre, books in self.inventory.items():

            if book_id in books:
                return genre, books[book_id]

        return None, None

    # Accept a valid book price
    def get_price(self):

        while True:
            try:
                price = float(input("Enter book price: "))

                if 0 < price < float("inf"):
                    return price

                print("Price must be positive.")

            except ValueError:
                print("Enter a valid price.")

    # Add a book
    def add_book(self):

        if not self.inventory:
            print("Add a genre first.")
            return

        try:
            book_id = int(input("Enter Book ID: "))

            if book_id <= 0:
                print("Book ID must be positive.")
                return

            if self.find_book(book_id)[1] is not None:
                print("Book ID already exists.")
                return

            genre = input("Enter genre: ").strip().title()

            if genre not in self.inventory:
                print("Genre does not exist.")
                return

            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()

            if not title or not author:
                print("Title and author cannot be empty.")
                return

            price = self.get_price()

            self.inventory[genre][book_id] = {
                "Title": title,
                "Author": author,
                "Price": price
            }

            self.availability[book_id] = True

            print("Book added successfully!")

        except ValueError:
            print("Invalid Book ID.")

    # Delete a book
    def delete_book(self):

        try:
            book_id = int(input("Enter Book ID to delete: "))

            genre, book = self.find_book(book_id)

            if book is None:
                print("Book not found.")
                return

            if not self.availability[book_id]:
                print("Cannot delete a borrowed book.")
                return

            del self.inventory[genre][book_id]
            del self.availability[book_id]

            print("Book deleted successfully!")

        except ValueError:
            print("Invalid Book ID.")

    # Edit a book
    def edit_book(self):

        try:
            book_id = int(input("Enter Book ID to edit: "))

            genre, book = self.find_book(book_id)

            if book is None:
                print("Book not found.")
                return

            print("\nCurrent Book Details:")
            print("Title:", book["Title"])
            print("Author:", book["Author"])
            print("Price:", book["Price"])
            print("Genre:", genre)

            print("\n1. Edit Title")
            print("2. Edit Author")
            print("3. Edit Price")
            print("4. Change Genre")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":

                title = input("Enter new title: ").strip()

                if title:
                    book["Title"] = title
                    print("Title updated successfully!")
                else:
                    print("Title cannot be empty.")

            elif choice == "2":

                author = input("Enter new author: ").strip()

                if author:
                    book["Author"] = author
                    print("Author updated successfully!")
                else:
                    print("Author cannot be empty.")

            elif choice == "3":

                book["Price"] = self.get_price()
                print("Price updated successfully!")

            elif choice == "4":

                new_genre = input("Enter new genre: ").strip().title()

                if new_genre not in self.inventory:
                    print("Genre does not exist.")
                    return

                self.inventory[new_genre][book_id] = book
                del self.inventory[genre][book_id]

                print("Genre changed successfully!")

            elif choice == "5":
                print("Returning to curator menu.")

            else:
                print("Invalid choice.")

        except ValueError:
            print("Invalid Book ID.")

    # Display genres
    def display_genres(self):

        print("\n========== AVAILABLE GENRES ==========")

        if not self.inventory:
            print("No genres available.")
            return

        for genre in self.inventory:
            print(genre)

    # Display books
    def display_books(self):

        print("\n========== AVAILABLE BOOKS ==========")

        if not self.inventory:
            print("No books available.")
            return

        for genre, books in self.inventory.items():

            print("\nGenre:", genre)

            if not books:
                print("No books in this genre.")
                continue

            for book_id, details in books.items():

                status = (
                    "Available"
                    if self.availability[book_id]
                    else "Borrowed"
                )

                print("\nBook ID:", book_id)
                print("Title:", details["Title"])
                print("Author:", details["Author"])
                print("Price: Rs.", details["Price"])
                print("Status:", status)
                print("------------------------")

# library = {
#     "Fiction": {
#         101: {
#             "Title": "The Alchemist",
#             "Author": "Paulo Coelho",
#             "Price": 500
#         },
#         102: {
#             "Title": "The Hobbit",
#             "Author": "J.R.R. Tolkien",
#             "Price": 500
#         }
#     }, 

#     "Mystery": 
#         103: {
#             "Title": "Gone Girl",
#             "Author": "Gillian Flynn",
#             "Price": 500
#         },
#         104: {
#             "Title": "The Silent Patient",
#             "Author": "Alex Michaelides",
#             "Price": 500
#         }
#     },

#     "Science": {
#         105: {
#             "Title": "A Brief History of Time",
#             "Author": "Stephen Hawking",
#             "Price": 500
#         },
#         106: {
#             "Title": "Cosmos",
#             "Author": "Carl Sagan",
#             "Price": 500
#         }
#     }
# }

class User:
    def __init__(self):
        pass

    def lookup(self, lookupdict):
        self.username = input("Enter username: ")
        self.password = input("Enter password: ")

        if self.username in lookupdict and lookupdict[self.username] == self.password:
            return 1

        return 0

class Seeker(User):
    visitors = {}
    def __init__(self):
        super().__init__()
        self.borrowed_books = []
        self.lends = 3

    def login(self):
        status = self.lookup(Seeker.visitors)
        if status:
            print(f"Welcome @{self.username}")
            return True
        
        
        while True:
            register = input("User not found in database. Would you like to register? (Y/N): ")

            if register.upper().strip() == 'Y':
                Seeker.visitors[self.username] = self.password
                print(f"Welcome @{self.username}")
                return True
            elif register.upper().strip() == 'N':
                return False
            else:
                print("Input must be either Y or N")
                
def borrow_book(self, library):
        try:
            book_id = int(input("Enter Book ID to borrow: "))
            genre, book = library.find_book(book_id)
            if book is None:
                print("Book not found.")
                return
            if not library.availability[book_id]:
                print("Book is already borrowed.")
                return
            if book_id in self.borrowed_books:
                print("You have already borrowed this book.")
                return
            self.borrowed_books.append(book_id)
            library.availability[book_id] = False
            print("Book borrowed successfully!")
            print("Title:", book["Title"])
        except ValueError:
            print("Invalid Book ID.")

def return_book(self, library):
    try:
        book_id = int(input("Enter Book ID to return: "))

        if book_id not in self.borrowed_books:
            print("You have not borrowed this book.")
            return
        genre, book = library.find_book(book_id)

        if book is None:
            print("Book not found.")
            return
        self.borrowed_books.remove(book_id)
        library.availability[book_id] = True
        print("Book returned successfully!")
        print("Title:", book["Title"])
    except ValueError:
        print("Invalid Book ID.")

def seeker_menu(self):
    while True:
        print("1. Explore genres")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")

        choice = input("Enter your choice: ")       
                
        if choice == '1':
            Library.display_genres()
        elif choice == '2':
            self.borrow_book(Library)
        elif choice == '3':
            self.return_book(Library)
        elif choice == "4":
            print("Exiting seeker menu...")
            break
        else:
            print("Invalid choice. Redirecting to seeker menu...")
        # 

class Curator(User):
    admins = {
        'batman': 'avishkaisbatman',
        'nobita': 'ayushisnobita'
    }
    def __init__(self):
        super().__init__()

    def login(self):
        status = self.lookup(Curator.admins)

        if status:
            print("Welcome Admin")
            return True
        else:
            print("No such admin found in database.")
            return False

    def display_seekers(self):
        print("\n========== REGISTERED SEEKERS ==========")

        if len(Seeker.visitors) == 0:
            print("No seekers registered.")
        else:
            for username in Seeker.visitors:
                print(username)

    def curator_menu(self, library):

        while True:
            print("\n========== CURATOR MENU ==========")
            print("1. Add Genre")
            print("2. Add Book")
            print("3. Delete Book")
            print("4. Edit Book")
            print("5. Display Seekers")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                library.add_genre()

            elif choice == "2":
                library.add_book()

            elif choice == "3":
                library.delete_book()

            elif choice == "4":
                library.edit_book()

            elif choice == "5":
                self.display_seekers()

            elif choice == "6":
                print("Exiting curator menu...")
                break
            else:
                print("Invalid choice. Redirecting to curator menu...")
            
# Welcome Screen and initial inputs

def welc_scrn():
    library = Library()

    print(
    '''
Welcome to Booksy! 
    - A whole library, minus the hassle'''
    )
    while True:
        print(
            '''
Select your role to proceed:
1. Curator 
2. Seeker
3. Exit''')
        
        choice = input("Enter number mentioned with the role: ")
        
        if choice.strip() == "1":
            curator = Curator()

            if curator.login():
                curator.curator_menu(library)

        elif choice.strip() == "2" :
            seeker = Seeker()
            if seeker.login():
                seeker.seeker_menu(library)
        elif choice.strip() == "3":
            print("Exiting from Booksy...")
            break
        else:
            print("Invalid choice. Redirecting to user menu...")

# start booksy
welc_scrn()
