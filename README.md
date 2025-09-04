# url-shortener

This project was developed as part of a test assignment.

A URL shortening service (similar to bit.ly)

## Functionality:
### URL shortening:

**[POST] /api/v1/shorten** - accepts a URL and returns a short link with a unique code. <BR> 
**Example request:**
```json
{
  "url": "https://example.com/"
}
```
**Example response:**
```json
{
    "short_url": "string",
    "code": "string"
}
```

### Redirect:

**[GET] /s/{code}** - redirects to the original URL and increments the click counter.

### URL statistics:

**[GET] /api/v1/stats/{code}** - Returns the original URL, number of clicks, and creation date. <BR>
**Example response:**
```json
{
    "full_url": "string",
    "counter": 0,
    "created_at": "2025-09-04T09:41:37.323Z"
}
```

### Docs:

**[GET] /docs** - Go to Swagger documentation


## Local project setup:

### Prepare .env:
```shell
cp .env.sample .env
```

### Set up virtual environment:
```shell
python -m venv venv
```

### Install Poetry:
```shell
pip install poetry
```

### Install dependencies:
```shell
poetry install
```

### Run the project:
```shell
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Running the project in Docker:

### Prepare .env:
```shell
cp .env.sample .env
```

### Run in Docker:
```shell
docker compose -f docker-compose.yml up --build -d
```
