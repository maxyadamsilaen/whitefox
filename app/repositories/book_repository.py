class BookRepository(object):
    def __init__(self):
        self._books = {}

    def save_book(self, book_data):
        self._books[book_data["id"]] = book_data
        return book_data

    def get_book_by_id(self, book_id):
        return self._books.get(book_id)


book_repository = BookRepository()