# class BookRepository(object):
#     def __init__(self):
#         self._books = {}
#
#     def save_book(self, book_data):
#         self._books[book_data["id"]] = book_data
#         return book_data
#
#     def get_book_by_id(self, book_id):
#         return self._books.get(book_id)
#
#
# book_repository = BookRepository()

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from app.config import settings


class BookRepository(object):
    def __init__(self):
        self._table = None

    def _get_table(self):
        if self._table is None:
            dynamodb = boto3.resource(
                "dynamodb",
                region_name=settings.AWS_REGION,
                endpoint_url=settings.DYNAMODB_ENDPOINT_URL
            )
            self._table = dynamodb.Table(settings.DYNAMODB_TABLE_NAME)
        return self._table

    def save_book(self, book_data):
        try:
            table = self._get_table()
            table.put_item(Item=book_data)
            return book_data
        except (BotoCoreError, ClientError) as exc:
            raise RuntimeError("Failed to save book to DynamoDB.") from exc

    def get_book_by_id(self, book_id):
        try:
            table = self._get_table()
            response = table.get_item(Key={"id": book_id})
            return response.get("Item")
        except (BotoCoreError, ClientError) as exc:
            raise RuntimeError("Failed to retrieve book from DynamoDB.") from exc


book_repository = BookRepository()