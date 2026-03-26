from app.repositories.book_repository import book_repository


class BookService(object):
    def create_book(self, book_data):
        return book_repository.save_book(book_data)

    def get_book(self, short_id):
        full_id = "/books/{0}".format(short_id)
        return book_repository.get_book_by_id(full_id)


book_service = BookService()