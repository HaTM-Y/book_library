import os 
library = {}
def os_clear():
    os.system("cls" if os.name == "nt" else "clear")
def add_book():
     while True:
            os_clear()
            while True:
                isbn = input("Enter ISBN: ")
                if isbn.isdigit(): 
                    break
                else:
                    os_clear()
                    print("Choose numbers only.....")
                    continue
            titel = input("Enter title: ")
            author = input("Enter author: ")
            library[isbn]= {"title" : titel, "author": author, "available": True }
            print(f"Book '{titel}' by {author} added to the catalog with ISBN {isbn}")
            fy = input("Do you want to add another book? y/n: ").lower()
            if fy =="y":
               continue
            else:
               break
def check_out_book():
    while True:
            os_clear()
            out_isbn = input("Enter ISBN to out: ")
            
            if out_isbn in library:
                if library[out_isbn]["available"]:
                    print(f"Book '{library[out_isbn]["title"]}' checked out successfull.")
                    library[out_isbn]["available"] = False
                else:
                    print("Sorry, the book is currently checked out.")
            else:
                print("This book does not exist...")
            fy = input("Would you like to borrow another book? y/n: ").lower()
            if fy =="y":
                continue
            else:
                break
def check_in_book ():
    while True:
            os_clear()
            in_isbn = input("Enter ISBN to In: ")
            if in_isbn in library:
                if not library[in_isbn]["available"]:
                    print(f"Book '{library[in_isbn]["title"]}' checked in successfull.")
                    library[in_isbn]["available"] = True
                else:
                    print("This book is indeed recovered.")
            else:
                print("This book does not exist...")
            fy = input("Would you like to retrieve another book?? y/n: ").lower()
            if fy =="y":
                continue
            else:
                break
def list_books ():
    while True:
            os_clear()
            print("Library Catalog:")
            for y in library:
                print(f"ISBN: {y}, Title: {library[y]["title"]}, Author: {library[y]["author"]}, Available: {library[y]["available"]}\n")
            fy = input("Do you want to return to the main menu? y/n ").lower()
            if fy =="n":
                continue
            else:
                break
while True:
    os_clear()
    print("Menu:\n1. Add Book\n2. Check Out Book\n3. check In Book\n4. List Books\n5. Exit")
    choose_number = input("Choose a number from 1 to 5: \n")
    if choose_number == "1":
        add_book()
    elif choose_number == "2":
        check_out_book()
    elif choose_number == "3":
        check_in_book()
    elif choose_number == "4":
        list_books()
    elif choose_number == "5":
        break
    else:
        print("Choose a number from the list.")
        input("Press any button")
        continue
    
