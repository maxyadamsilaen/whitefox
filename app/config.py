import os


class Settings(object):
    AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
    DYNAMODB_TABLE_NAME = os.getenv("DYNAMODB_TABLE_NAME", "books")
    DYNAMODB_ENDPOINT_URL = os.getenv("DYNAMODB_ENDPOINT_URL")


settings = Settings()