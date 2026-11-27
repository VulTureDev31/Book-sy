library = {
    "Fiction": {
        101: {
            "Title": "The Alchemist",
            "Author": "Paulo Coelho",
            "Price": 500
        },
        102: {
            "Title": "The Hobbit",
            "Author": "J.R.R. Tolkien",
            "Price": 500
        }
    },

    "Mystery": {
        103: {
            "Title": "Gone Girl",
            "Author": "Gillian Flynn",
            "Price": 500
        },
        104: {
            "Title": "The Silent Patient",
            "Author": "Alex Michaelides",
            "Price": 500
        }
    },

    "Science": {
        105: {
            "Title": "A Brief History of Time",
            "Author": "Stephen Hawking",
            "Price": 500
        },
        106: {
            "Title": "Cosmos",
            "Author": "Carl Sagan",
            "Price": 500
        }
    }
}

class User:
    def __init__(self):
        pass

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
    3. Check Record
''')
            while True:
                self.action = input("Enter number mentioned with action:")
                if self.action == '1':
                    pass
                elif self.action == '2':
                    pass
                elif self.action == '3':
                    pass
                else:
                    print("Input must be either 1 2 or 3")
        elif not status:
            while True:
                self.register = input("User not found in database. Would you like to register? (Y/N): ")
                if self.register.upper().strip() == 'Y':
                    Visitor.visitors.update({self.username: self.password})
                    self.login(1)
                elif self.register.upper().strip() == 'N':
                    welc_scrn()
                else:
                    print("Input must be either Y or N")
                    continue
                break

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
            print("Welcome Admin")
        elif not status:
            print("No such admin found in database.")
            welc_scrn()

# Welcome Screen and initial inputs
def welc_scrn():
    print(
        '''
    Welcome to Booksy! 
        - A whole library, minus the hassle

Select your role to proceed:
    1. Curator 
    2. Seeker
        '''
    )
    while True:
        login = input("Enter number mentioned with the role")
        if login.lower().strip() == "2" :
            user = Visitor()
        elif login.lower().strip() == "1":
            user = Admin()
        else:
            print("Inputs must be from the given choices!!".upper())
            continue
        user.login()
        break


welc_scrn()