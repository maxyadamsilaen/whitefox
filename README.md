# FastAPI Books API

REST API for the coding challenge using:

- Python
- FastAPI
- AWS DynamoDB
- AWS API Gateway
- AWS Lambda
- Serverless Framework

Available endpoints:

- `POST /api/books`
- `GET /api/books/{id}`
- `GET /health`

## Prerequisites

- Python 3.12
- Node.js 18+ or 20+
- Valid AWS credentials for deployment

## Setup Local

1. Create a virtual environment and install Python dependencies:

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Install Serverless dependencies:

```bash
npm install
```

3. Run the API locally:

```bash
uvicorn app.main:app --reload
```

The server will be available at `http://127.0.0.1:8000`.

## Running Tests

The test suite is designed to run without external AWS resources:

- Unit tests mock the service layer
- The integration test exercises the FastAPI -> service -> repository flow with an in-memory fake DynamoDB table

Run:

```bash
pytest -q
```

## Environment Variables

- `AWS_REGION`: AWS region, default `ap-southeast-1`
- `DYNAMODB_TABLE_NAME`: DynamoDB table name, default `books`
- `DYNAMODB_ENDPOINT_URL`: optional, can be used for DynamoDB Local
- `CORS_ALLOW_ORIGINS`: comma-separated origins, default `*`

## Deploy to AWS

This project is deployed as:

- AWS Lambda running FastAPI via Mangum
- AWS API Gateway HTTP API as the public endpoint
- A DynamoDB table provisioned by CloudFormation from `serverless.yml`

Deploy:

```bash
npm run deploy
```

After deployment finishes, take the API Gateway endpoint from the Serverless output and use:

```bash
POST https://<api-gateway-url>/api/books
GET https://<api-gateway-url>/api/books/{id}
```

## Browser Access

HTTP API CORS is enabled in `serverless.yml`, and FastAPI also adds CORS middleware, so the endpoint can be called directly from a browser-based web application.
