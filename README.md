# Image Storage Service

A cloud-native backend service for uploading, storing, listing, downloading, and deleting images with metadata persistence using FastAPI, S3, and DynamoDB.

---

# Architecture

```text
Client
   ↓
FastAPI Application
   ↓
Service Layer
   ↓
S3 (Image Storage)
DynamoDB (Metadata Storage)
```

---

# Tech Stack

| Technology  | Purpose              |
| ----------- | -------------------- |
| Python 3.11 | Backend language     |
| FastAPI     | API framework        |
| Uvicorn     | ASGI server          |
| boto3       | AWS SDK              |
| LocalStack  | Local AWS emulation  |
| Docker      | Container runtime    |
| S3          | Object storage       |
| DynamoDB    | Metadata persistence |
| pytest      | Testing framework    |

---

# Features

* Upload image with metadata
* Store images in S3
* Store metadata in DynamoDB
* List all uploaded images
* Filter images by:

  * uploaded_by
  * image_type
* Generate presigned download URLs
* Delete images and metadata
* Unit and integration tests
* Local AWS environment using LocalStack

---

# Project Structure

```text
image-service/
│
├── services/
│   ├── storage_service.py
│   └── metadata_service.py
│
├── tests/
│   └── test_main.py
│
├── main.py
├── docker-compose.yml
├── setup_localstack.sh
├── requirements.txt
└── README.md
```

---

# Prerequisites

Install the following:

* Python 3.11+
* Docker Desktop
* AWS CLI
* VS Code (recommended)

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository-url>

cd image-service
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv venv
```

Activate virtual environment:

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure AWS CLI

```bash
aws configure
```

Use:

```text
AWS Access Key ID: test
AWS Secret Access Key: test
Default region: us-east-1
Default output format: json
```

---

## 5. Start LocalStack Environment

```bash
./setup_localstack.sh
```

This script:

* starts LocalStack
* creates S3 bucket
* creates DynamoDB table

---

# Running the Application

Start FastAPI server:

```bash
uvicorn main:app --reload
```

Application will run on:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

# API Endpoints

---

## 1. Upload Image

### Endpoint

```text
POST /upload
```

### Form Data

| Field       | Type       |
| ----------- | ---------- |
| file        | image file |
| uploaded_by | string     |
| image_type  | string     |

### Example

```bash
curl -X POST "http://127.0.0.1:8000/upload" \
-F "file=@sample.png" \
-F "uploaded_by=ishaan" \
-F "image_type=png"
```

---

## 2. List Images

### Endpoint

```text
GET /images
```

### Example

```bash
curl "http://127.0.0.1:8000/images"
```

---

## 3. Filter Images

### Filter By User

```bash
curl "http://127.0.0.1:8000/images?uploaded_by=ishaan"
```

### Filter By Image Type

```bash
curl "http://127.0.0.1:8000/images?image_type=png"
```

---

## 4. View / Download Image

### Endpoint

```text
GET /images/{image_id}
```

### Example

```bash
curl "http://127.0.0.1:8000/images/<image_id>"
```

Returns:

* image metadata
* presigned S3 download URL

---

## 5. Delete Image

### Endpoint

```text
DELETE /images/{image_id}
```

### Example

```bash
curl -X DELETE \
"http://127.0.0.1:8000/images/<image_id>"
```

---

# Running Tests

Ensure:

* Docker Desktop is running
* LocalStack is running

Run tests:

```bash
python -m pytest
```

---

# Storage Design

## S3

Used for storing:

* image binaries
* uploaded files

Objects are stored using:

```text
<uuid>_<original_filename>
```

to prevent filename collisions.

---

## DynamoDB

Used for storing metadata:

Example:

```json
{
  "image_id": "uuid",
  "original_filename": "sample.png",
  "stored_filename": "uuid_sample.png",
  "uploaded_by": "ishaan",
  "image_type": "png",
  "s3_path": "s3://image-bucket/uuid_sample.png"
}
```

---

# Logging and Error Handling

The application includes:

* structured logging
* AWS exception handling
* graceful failure propagation

Implemented using:

* Python logging module
* botocore ClientError handling

---

# Design Decisions

## Why S3 for Images?

Object storage is optimized for:

* scalability
* durability
* large binary files

---

## Why DynamoDB for Metadata?

DynamoDB provides:

* fast key-value access
* serverless scalability
* flexible schema

---

## Why Presigned URLs?

Presigned URLs:

* avoid exposing buckets publicly
* provide temporary secure access
* reduce backend load

---

# Author

Ishaan Arora
