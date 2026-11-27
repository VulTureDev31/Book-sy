library = {
    "Fiction": {
        101: {
            "Title": "The Alchemist",
            "Author": "Paulo Coelho",
            "Rent": 500
        },
        102: {
            "Title": "The Hobbit",
            "Author": "J.R.R. Tolkien",
            "Rent": 500
        }
    },

    "Mystery": {
        103: {
            "Title": "Gone Girl",
            "Author": "Gillian Flynn",
            "Rent": 500
        },
        104: {
            "Title": "The Silent Patient",
            "Author": "Alex Michaelides",
            "Rent": 500
        }
    },

    "Science": {
        105: {
            "Title": "A Brief History of Time",
            "Author": "Stephen Hawking",
            "Rent": 500
        },
        106: {
            "Title": "Cosmos",
            "Author": "Carl Sagan",
            "Rent": 500
        }
    }
}
free_bookID = [107]

class User:

    def __init__(self):
        pass

    def take_input(conditions: tuple):
        while True:
            user_input = input("Enter the number to perform action: ")
            for i in conditions:
                if user_input.strip() == str(i):
                    return user_input
            print("Input must be a number from given choices!".upper())
            continue

    def lookup(self, lookupdict):
        self.username = input("username: ")
        self.password = input("password: ")

        if self.username in lookupdict and lookupdict[self.username] == self.password:
            return 1
        else:
            return 0

class Visitor(User):
    visitors = {}
    def __init__(self):
        super().__init__()
        self.books = []
        self.lends = 3
    def login(self):
        status = self.lookup(Visitor.visitors)
        if status:
            print(f"Welcome @{self.username}")
            print('''
Would you like to:
    1. Explore the Library
    2. Return a Book
    3. Check your record
''')
            self.action = self.take_input((1,2,3))
            if self.action == '1':
                pass
            elif self.action == '2':
                pass
            elif self.action == '3':
                pass
            else:
                print("Input must be either 1 2 or 3")
        elif not status:
            print("""
User not found in database. Would you like to:
    1. Register
    2. Exit
""")
            self.register = self.take_input((1,2))
            if self.register.upper().strip() == '1':
                Visitor.visitors.update({self.username: self.password})
                self.login(1)
            elif self.register.upper().strip() == '2':
                welc_scrn()

class Admin(User):
    admins = {
        'batman': 'avishkaisntworthyenough',
        'nobita': 'ayushisntdumbenough'
    }

    def __init__(self):
        super().__init__()
    
    def login(self):
        status = self.lookup(Admin.admins)
        if status:
            return self.admin_menu()
        elif not status:
            print("No such admin found in database.")
            welc_scrn()

    def admin_menu(self):
        print(f"Welcome back Admin @{self.username}")
        self.admin_action()
    
    def admin_action(self):
        print("""
Choose the action you would like to perform:
    1. Add a new book
    2. Modify an existing book
    3. Check records
    4. LogOut
""")
        self.action = self.take_input((1,2,3,4))
        if self.action == "1":
            return self.add_book()
        elif self.action == "2":
            return self.modify_book()
        elif self.action == "3":
            pass
        elif self.action == "4":
            pass
        
    def add_book(self):
        print("Choose the genre you would like to add the book for:")
        print("0. Create a New Genre")
        print("Choose the genre you would like to add the book for:")
        for i in enumerate(library.keys()):
            print(i)
        inputs = [i for i in range(len(library.keys()) + 1)]
        self.genrenum = self.take_input((inputs))
        if self.genrenum == 0:
            self.genre = input("Name of the genre: ")
        else:
            self.genre = list(library.keys())[self.genrenum - 1]
        self.bookid = free_bookID.pop()
        # Add next available book id (ie current book id + 1) to available ids
        if not free_bookID:
            free_bookID.append(self.bookid + 1)
        self.bookinfo = input("Enter book title, author and rent separated by comma: ").split(",")
        new_book = {
            self.genre.strip().title(): {
                self.bookid: {
                    "Title": self.bookinfo[0].strip().title(),
                    "Author": self.bookinfo[1].strip().title(),
                    "Rent": int(self.bookinfo[2])
                }
            }
        }
        library.update(new_book)
        del new_book
        print("Book has been added successfully to the library!")
        print("""
Would you like to:
    1. Add another book
    2. Explore actions
""")
        self.action = self.take_input(1,2)
        if self.action == 1:
            return self.add_book()
        elif self.action == 2:
            return self.admin_action()

    def modify_book(self):
        print("Choose the genre you would like to modify the book for:")
        for i in enumerate(library.keys()):
            print(i)
        inputs = [i+1 for i in range(len(library.keys()))]
        self.genrenum = self.take_input((inputs))
        self.genre = list(library.keys())[self.genrenum - 1]
        print("Books in the given genre:")
        for id, book in library[self.genre]:
            print(f"\tBook ID: {id}\n\tName: {book["Title"]}\n\tAuthor: {book["Author"]}\n\tRent: {book["Rent"]}\n")
        self.editbook = input("Enter the book id you wanna alter: ").split(",")
        new_book = {
            id: {
                "Title": self.editbook[0].strip().title(),
                "Author": self.editbook[1].strip().title(),
                "Rent": int(self.editbook[0])
            }
        }
        library[self.genre].update(new_book)
        print("The book info has been updated!")
        del new_book
        print("""
Would you like to:
    1. Modify another book
    2. Explore actions
""")
        self.action = self.take_input(1,2)
        if self.action == 1:
            return self.modify_book()
        elif self.action == 2:
            return self.admin_action()


# Welcome Screen and initial inputs
def welc_scrn():
    print(
        '''
    Welcome to Booksy! 
        - A whole library, minus the hassle

Select your role to proceed:
    1. Curator 
    2. Seeker
''')
    login = User.take_input((1,2))

    if login.lower().strip() == "1" :
        user = Admin()
    elif login.lower().strip() == "2":
        user = Visitor()

    user.login()


welc_scrn()
