import Pyro4

@Pyro4.expose
class BookCatalog:
    def __init__(self):
        self.books = {
            1: {"title": "1984", "author": "George Orwell"},
            2: {"title": "The Alchemist", "author": "Paulo Coelho"}
        }

    def list_books(self):
        return self.books

    def search_book(self, title):
        return {bid: b for bid, b in self.books.items() if title.lower() in b["title"].lower()}
