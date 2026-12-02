# BOOKSY - LIBRARY MANAGEMENT SYSTEM

import time

class Library:

    def __init__(self):

        # Initialise inventory
        self.inventory = {
        "Fiction": {
            101: {
                "Title": "The Alchemist",
                "Author": "Paulo Coelho",
                "Rent": 500,
                "Quantity": 4
            },
            102: {
                "Title": "The Hobbit",
                "Author": "J.R.R. Tolkien",
                "Rent": 500,
                "Quantity": 4
            }
        }, 
        
        "Mystery": {
            103: {
                "Title": "Gone Girl",
                "Author": "Gillian Flynn",
                "Rent": 500,
                "Quantity": 4
            },
            104: {
                "Title": "The Silent Patient",
                "Author": "Alex Michaelides",
                "Rent": 500,
                "Quantity": 4
            }
        },
    
        "Science": {
            105: {
                "Title": "A Brief History of Time",
                "Author": "Stephen Hawking",
                "Rent": 500,
                "Quantity": 4
            },
            106: {
                "Title": "Cosmos",
                "Author": "Carl Sagan",
                "Rent": 500,
                "Quantity": 4
            }
        }
    }

        # Tracks login history
        self.logins = {
        "Curators": {},
        "Seekers": {}
    }

        # Track book availability
        self.availability = {}

        #Available Book IDs
        self.free_bookID = [107]

        #Initialises a user
        self.user = None

        #Initialise a curator
        self.curator = None

        #Initialise a seeker
        self.seeker = None

        #Initialise seekers' logins
        self.seekers = {}

        #Initialise curators' logins
        self.curators = {
            'batman': 'avishkaisbatman',
            'nobita': 'ayushisnobita'
        }

        #Store borrowings in a dictionary
        self.borrowed = {}

    #Login History
    def records(self):
        for title, users in self.logins.items():
            if self.logins[title]:
                print(f"{title}:")
            for username, history in users.items():
                print("\n   User:", username)
                for login in history:
                    if title == "Curators":
                        print(f"""
            Login: {login["Login"]}
            Logout: {login["Logout"]}""")
                    elif title == "Seekers":
                        borrowing = self.borrowed.get(username, None)
                        print(f"""
            Login: {login["Login"]}
            Logout: {login["Logout"]}
            Borrowings: {self.borrowed[username]}""")

    #Borrow Book
    def borrow_book(self):
        if len(self.borrowed[self.seeker.username]) >= 3:
            print("You reached the maximum borrowing capacity")
            return
        try:
            book_id = int(input("Enter Book ID to borrow: "))
            genre, book = self.find_book(book_id)
            if book is None:
                print("Book not found.")
                return
            if not self.inventory[genre][book_id]["Quantity"]:
                print("Book is out of stock.")
                return 
            if book_id in self.borrowed[self.seeker.username]:
                print("You have already borrowed this book.")
                return
            self.borrowed[self.seeker.username].append(book_id)
            self.inventory[genre][book_id]["Quantity"] -= 1
            print("Book borrowed successfully!")
            print("Title:", book["Title"])
        except ValueError:
            print("Invalid Book ID.")

    # Return a Book
    def return_book(self):
        try:
            book_id = int(input("Enter Book ID to return: "))

            if book_id not in self.borrowed[self.seeker.username]:
                print("You have not borrowed this book.")
                return
            genre, book = self.find_book(book_id)

            if book is None:
                print("Book not found.")
                return
            self.inventory[genre][book_id]["Quantity"] += 1
            self.borrowed[self.seeker.username].remove(book_id)
            print("Book returned successfully!")
            print("Title:", book["Title"])
        except ValueError:
            print("Invalid Book ID.")

    # Add a new genre
    # def add_genre(self):

    #     genre = input("Enter genre name: ").strip().title()

    #     if not genre:
    #         print("Genre name cannot be empty.")

    #     elif genre in self.inventory:
    #         print("Genre already exists.")

    #     else:
    #         self.inventory[genre] = {}
    #         print("Genre added successfully!")

    # Find a book across all genres
    def find_book(self, book_id):

        for genre, books in self.inventory.items():

            if book_id in books:
                return genre, books[book_id]

        return None, None

    # Accept a valid book price
    # def get_price(self):

    #     while True:
    #         try:
    #             price = float(input("Enter book price: "))

    #             if 0 < price < float("inf"):
    #                 return price

    #             print("Price must be positive.")

    #         except ValueError:
    #             print("Enter a valid price.")

    # Add a book
    def add_book(self):

        print("Choose the genre you would like to add the book for:")
        print("0. Create a New Genre")

        for index, genre in enumerate(self.inventory.keys(), start=1):
            print(f"{index}. {genre}")
        inputs = [i for i in range(len(self.inventory.keys()) + 1)]
        self.genre_choice = self.user.take_input((inputs))
        if self.genre_choice == "0":
            self.genre = input("Name of the genre: ")
            self.inventory.update({self.genre.title().strip(), {}})
        else:
            self.genre = list(self.inventory.keys())[int(self.genre_choice) - 1]
        self.bookid = self.free_bookID.pop()
        # Add next available book id (ie current book id + 1) to available ids
        if not self.free_bookID:
            self.free_bookID.append(self.bookid + 1)
        self.bookinfo = input("Enter book title, author, rent and quantity separated by comma: ").split(",")
        new_book = {
                self.bookid: {
                    "Title": self.bookinfo[0].strip().title(),
                    "Author": self.bookinfo[1].strip().title(),
                    "Rent": int(self.bookinfo[2]),
                    "Quantity": int(self.bookinfo[3])
                }
        }
        self.inventory[self.genre].update(new_book)
        del new_book
        print("Book has been added successfully to the library!")
        print("""
Would you like to:
    1. Add another book
    2. Explore actions
""")
        self.action = self.user.take_input((1,2))
        if self.action == "1":
            return self.add_book() 
        elif self.action == "2":
            return
    '''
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
    '''

    #Modify a Book
#     def modify_book(self):
#         print("Choose the genre you would like to modify the book for:")
#         for index, genre in enumerate(self.inventory.keys(), start=1):
#             print(f"{index}. {genre}")
#         inputs = [i+1 for i in range(len(self.inventory.keys()))]
#         self.genre_choice = int(self.user.take_input((inputs)))
#         self.genre = list(self.inventory.keys())[self.genre_choice - 1]
#         print("Books in the given genre:")
#         for id, book in self.inventory[self.genre].items():
#             print(f"\tBook ID: {id}\n\tName: {book["Title"]}\n\tAuthor: {book["Author"]}\n\tRent: {book["Rent"]}\n")
#         self.bookid = int(input("Enter the book id you wanna alter: "))
#         self.bookinfo = input("Enter book title, author and rent separated by comma: ").split(",")
#         new_book = {
#             self.bookid: {
#                 "Title": self.bookinfo[0].strip().title(),
#                 "Author": self.bookinfo[1].strip().title(),
#                 "Rent": int(self.bookinfo[2])
#             }
#         }
#         self.inventory[self.genre].update(new_book)
#         print("The book info has been updated!")
#         del new_book
#         print("""
# Would you like to:
#     1. Modify another book
#     2. Explore actions
# """)
#         self.action = self.user.take_input((1,2))
#         if self.action == "1":
#             return self.modify_book()
#         elif self.action == "2":
#             return

    # Delete a book
    def delete_book(self):

        while True:
            try:
                self.book_id = int(input("Enter Book ID to delete: "))

                genre, book = self.find_book(self.book_id)

                if book is None:
                    print("Book not found.")
                    return

                for books in self.borrowed.values():
                    if self.book_id in books:
                        print("Cannot delete a borrowed book.")
                        return

                # if self.book_id in self.borrowed.keys():
                #     print("Cannot delete a borrowed book.")
                #     return

                self.free_bookID.append(self.book_id)
                del self.inventory[genre][self.book_id]
                # del self.availability[book_id]

                print("Book deleted successfully!")
                return

            except ValueError:
                print("Invalid Book ID.")

    # Edit a book
    # def edit_book(self):

    #     try:
    #         book_id = int(input("Enter Book ID to edit: "))

    #         genre, book = self.find_book(book_id)

    #         if book is None:
    #             print("Book not found.")
    #             return

    #         print("\nCurrent Book Details:")
    #         print("Title:", book["Title"])
    #         print("Author:", book["Author"])
    #         print("Price:", book["Rent"])
    #         print("Genre:", genre)

    #         print("\n1. Edit Title")
    #         print("2. Edit Author")
    #         print("3. Edit Price")
    #         print("4. Change Genre")
    #         print("5. Exit")

    #         choice = input("Enter choice: ")

    #         if choice == "1":

    #             title = input("Enter new title: ").strip()

    #             if title:
    #                 book["Title"] = title
    #                 print("Title updated successfully!")
    #             else:
    #                 print("Title cannot be empty.")

    #         elif choice == "2":

    #             author = input("Enter new author: ").strip()

    #             if author:
    #                 book["Author"] = author
    #                 print("Author updated successfully!")
    #             else:
    #                 print("Author cannot be empty.")

    #         elif choice == "3":

    #             book["Rent"] = self.get_price()
    #             print("Price updated successfully!")

    #         elif choice == "4":

    #             new_genre = input("Enter new genre: ").strip().title()

    #             if new_genre not in self.inventory:
    #                 print("Genre does not exist.")
    #                 return

    #             self.inventory[new_genre][book_id] = book
    #             del self.inventory[genre][book_id]

    #             print("Genre changed successfully!")

    #         elif choice == "5":
    #             print("Returning to curator menu.")

    #         else:
    #             print("Invalid choice.")

    #     except ValueError:
    #         print("Invalid Book ID.")

    # Display genres
    # def display_genres(self):

    #     print("\n========== AVAILABLE GENRES ==========")

    #     if not self.inventory:
    #         print("No genres available.")
    #         return

    #     for genre in self.inventory:
    #         print(genre)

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
                    if details["Quantity"]
                    else "Borrowed"
                )

                print("\nBook ID:", book_id)
                print("Title:", details["Title"])
                print("Author:", details["Author"])
                print("Price: Rs.", details["Rent"])
                print("Status:", status)
                print("------------------------")
        return

class User:
    def __init__(self, library):
        self.library = library

    def lookup(self, lookupdict):
        self.username = input("Enter username: ")
        if self.username in lookupdict:
            password = lookupdict[self.username]
            for i in range(3):
                self.password = input("Enter password: ")
                if self.password == password:
                    return 1
                print(f"Wrong password entered!! {2-i} attempts remaining!")
            print("You exceeded the login limit. Redirecting to welcome screen...")
            time.sleep(0.5)
            return 2
        else:
            return 0

    def take_input(self, conditions: tuple):
        self.conditions = [str(i) for i in conditions]
        while True:
            self.user_input = input("Enter number to select the option: ").strip()
            if self.user_input in self.conditions:
                return self.user_input
            print("Input must be from the given choices!!")
            continue

    def logout(self, title):
        print("Logging Out...")
        self.library.logins[title][self.username][-1].update({"Logout": time.ctime(time.time())})
        del self
        time.sleep(1)
        print("Returning to Welcome Screen...")
        time.sleep(0.5)
        # return welc_scrn()


class Seeker(User):
    def __init__(self, library):
        super().__init__(library)
        # self.books = []
        self.lends = 3
        self.borrowed_books = []

    def login(self):
        status = self.lookup(self.library.seekers)
        if status == 1:
            self.library.seeker = self
            self.library.logins["Seekers"].setdefault(self.username, []).append({"Login": time.ctime(time.time()), "Logout": "Active"})
            self.library.borrowed.setdefault(self.username, [])
            print(f"Welcome @{self.username}")
            return self.seeker_menu()
        elif not status:
            while True:
                self.register = input("User not found in database. Would you like to register? (Y/N): ")
                if self.register.upper().strip() == 'Y':
                    self.password = input("Enter Password: ")
                    self.library.seekers.update({self.username: self.password})
                    print("User has been registered. Please login again!")
                    return
                elif self.register.upper().strip() == 'N':
                    return
                else:
                    print("Input must be either Y or N")
                    continue
        elif status == 2:
            return

#             print('''
# Would you like to:
#     1. Explore the Library
#     2. Borrow a Book
#     3 Return a Book
#     4. Check Record
# ''')
#             while True:
#                 self.action = input("Enter number mentioned with action:")
#                 if self.action == '1':
#                     pass
#                 elif self.action == '2':
#                     pass
#                 elif self.action == '3':
#                     pass
#                 else:
#                     print("Input must be either 1 2 or 3")
#         elif not status:
#         return welc_scrn()
    
    def seeker_menu(self):
        while True:
            print("""
\n========== SEEKER MENU ==========

1. Explore the Library
2. Borrow a Book
3. Return a Book
4. LogOut
""")
            choice = self.take_input((1,2,3,4))   

            if choice == '1':
                self.library.display_books()
            elif choice == '2':
                self.library.borrow_book()
                # self.borrow_book(Library)
            elif choice == '3':
                self.library.return_book()
                # self.return_book(Library)
            elif choice == "4":
                print("Exiting seeker menu...")
                return self.logout("Seekers")
            else:
                print("Invalid choice. Redirecting to seeker menu...")

class Curator(User):

    def __init__(self, library):
        super().__init__(library)

    def login(self):
        status = self.lookup(self.library.curators)
        if status == 1:
            self.library.curator = self
            self.library.logins["Curators"].setdefault(self.username, []).append({"Login": time.ctime(time.time()), "Logout": "Active"})
            print("Welcome back Admin!")
            return self.curator_menu()
        elif not status:
            print("No such admin found in database.")
            print("Redirecting to main menu...")
            return 
        elif status == 2:
            return

    def curator_menu(self):

        while True:
            print("""
\n========== CURATOR MENU ==========

1. Display Books
2. Add a new Book
3. Delete an existing Book
4. Check Records
5. LogOut
""")

            choice = self.take_input((1,2,3,4,5))

            if choice == "1":
                self.library.display_books()

            elif choice == "2":
                self.library.add_book()

            # elif choice == "3":
            #     self.library.modify_book()

            elif choice == "3":
                self.library.delete_book()

            elif choice == "4":
                self.library.records()

            elif choice == "5":
                return self.logout("Curators")
                # break
            else:
                print("Invalid choice. Redirecting to curator menu...")
            

# Welcome Screen and initial inputs
def welc_scrn():
    while True:
        # visitor = User()
        print(
        '''
Welcome to Booksy! 
    - A whole library, minus the hassle'''
        )
        print('''
Select your role to proceed:
    1. Curator 
    2. Seeker
    3. Exit
    ''')
        while True:
            login = input("Enter number to choose option: ").strip()
            if login in ("1", "2", "3"):
                break
            print("Input must be from the given number choices!")
        
        if login.strip() == "1":
            user = Curator(lib)
            # lib.curator = user
        elif login.strip() == "2" :
            user = Seeker(lib)
            # lib.seeker = user
        elif login.strip() == "3":
            print("Exiting from Booksy...")
            time.sleep(0.5)
            return
            # break
        else:
            print("Invalid choice. Redirecting to main menu...")

        lib.user = user
        user.login()

lib = Library()
welc_scrn()
