class BorrowLimitExceeded(Exception):
    pass


class Member:
    def __init__(self, member_id, name, membership_type):
        self.member_id = member_id
        self.name = name
        self.membership_type = membership_type
        self.__borrowed_books = 0

    def get_borrowed_books(self):
        return self.__borrowed_books

    def set_borrowed_books(self, books):
        if books >= 0:
            self.__borrowed_books = books

    def borrow_book(self, number):
        pass

    def return_book(self, number):
        if number > self.__borrowed_books:
            print("Cannot return more books than currently borrowed.")
        else:
            self.__borrowed_books -= number

    def display_details(self):
        pass


class RegularMember(Member):
    MAX_LIMIT = 3

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Regular")

    def borrow_book(self, number):
        if self.get_borrowed_books() + number > self.MAX_LIMIT:
            raise BorrowLimitExceeded(
                "Regular Member can borrow a maximum of 3 books."
            )

        self.set_borrowed_books(
            self.get_borrowed_books() + number
        )

    def display_details(self):
        print(f"Member ID        : {self.member_id}")
        print(f"Name             : {self.name}")
        print(f"Membership Type  : {self.membership_type}")
        print(f"Books Borrowed   : {self.get_borrowed_books()}")
        print(
            f"Remaining Limit  : "
            f"{self.MAX_LIMIT - self.get_borrowed_books()}"
        )


class PremiumMember(Member):
    MAX_LIMIT = 10

    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Premium")

    def borrow_book(self, number):
        if self.get_borrowed_books() + number > self.MAX_LIMIT:
            raise BorrowLimitExceeded(
                "Premium Member can borrow a maximum of 10 books."
            )

        self.set_borrowed_books(
            self.get_borrowed_books() + number
        )

    def display_details(self):
        print(f"Member ID        : {self.member_id}")
        print(f"Name             : {self.name}")
        print(f"Membership Type  : {self.membership_type}")
        print(f"Books Borrowed   : {self.get_borrowed_books()}")
        print(
            f"Remaining Limit  : "
            f"{self.MAX_LIMIT - self.get_borrowed_books()}"
        )

members = []

n = int(input("Enter number of members: "))

for i in range(n):
    print(f"\nMember {i + 1}")

    member_id = input("Member ID: ")
    name = input("Name: ")
    membership_type = input(
        "Membership Type (Regular/Premium): "
    )

    books_to_borrow = int(input("Books to Borrow: "))

    if membership_type.lower() == "regular":
        member = RegularMember(member_id, name)

    elif membership_type.lower() == "premium":
        member = PremiumMember(member_id, name)

    else:
        print("Invalid Membership Type")
        continue

    try:
        member.borrow_book(books_to_borrow)

        books_to_return = int(
            input("Books to Return (Enter 0 if none): ")
        )

        member.return_book(books_to_return)
        members.append(member)

    except BorrowLimitExceeded as error:
        print(f"\nBorrowLimitExceeded: {error}")

print("\n----------- MEMBER DETAILS -----------\n")

for member in members:
    member.display_details()
    print("\n--------------------------------------\n")