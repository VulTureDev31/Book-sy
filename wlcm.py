def welc_scrn():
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
        login = input("Enter number mentioned with the role: ")
        
        if login.lower().strip() == "1":
            print("1")
        elif login.lower().strip() == "2" :
            print("2")
        elif login.lower().strip() == "3":
            print("Exiting from Booksy...")
            break
        else:
            print("Invalid choice. Redirecting to user menu...")
welc_scrn()