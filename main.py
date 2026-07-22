import manager
while True:
    print("___Welcome to the Library_____\n" \
    "Please select your query:\n" \
    "1. Add a book\n" \
    "2. View all Books\n" \
    "3. Search a book\n" \
    "4. Update a book\n" \
    "5.Remove a book\n" \
    "6.Borrow a book\n" \
    "7.Return a book\n" \
    "8. Exit\n")
    try:
        user = int(input())
        if user == 1:
            manager.add_book()
        elif user == 2:
            manager.view_books()
        elif user == 3:
            by_what = input("Please type what do you want to search using(Title/Isbn/Author/Year/Availability): ")
            value = input("Enter the value: ")
            manager.search_book(by_what,value)
        elif user == 4:
            isbn = input("Please enter the isbn: ")
            manager.update_book(isbn)
        elif user == 5:
            manager.remove_book()
        elif user == 6:
            manager.borrow_book()
        elif user == 7:
            manager.return_book()
        elif user == 8:
            print("Thanks for using our Library\n")
            break
        else:
            print("Please type a number between 1-8 only\n")
    except ValueError:
        print("Please enter integer value only\n")