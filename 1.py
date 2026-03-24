class LibraryCard:
    def __init__(self, name, card_id):
        self.name = name
        self.card_id = card_id
        self.books_borrowed = []

    def borrow_book(self, book):
        self.books_borrowed.append(book)
        print(f"{book} borrowed successfully.")

    def return_book(self, book):
        if book in self.books_borrowed:
            self.books_borrowed.remove(book)
            print(f"{book} returned successfully.")
        else:
            print("Book not found in your list.")

    def show_details(self):
        print("\n--- Library Card Details ---")
        print("Name:", self.name)
        print("Card ID:", self.card_id)
        print("Books Borrowed:", self.books_borrowed)


# Main Program
name = input("Enter your name: ")
card_id = input("Enter your card ID: ")

user = LibraryCard(name, card_id)

while True:
    print("\n1. Borrow Book")
    print("2. Return Book")
    print("3. Show Details")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        user.borrow_book(book)

    elif choice == "2":
        book = input("Enter book name: ")
        user.return_book(book)

    elif choice == "3":
        user.show_details()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")