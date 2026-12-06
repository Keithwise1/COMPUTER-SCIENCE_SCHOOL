import Pyro4

@Pyro4.expose
class IssueService:
    def __init__(self):
        self.issued_books = {}

    def issue_book(self, member_id, book_id):
        if book_id in self.issued_books:
            raise Exception("Book already issued.")
        self.issued_books[book_id] = member_id
        return f"Book {book_id} issued to member {member_id}."

    def return_book(self, member_id, book_id):
        if self.issued_books.get(book_id) != member_id:
            raise Exception("This book is not issued to this member.")
        del self.issued_books[book_id]
        return f"Book {book_id} returned by member {member_id}."
