#!/bin/bash

echo "Starting LocalStack..."

docker compose up -d

echo "Waiting for LocalStack to initialize..."
sleep 10

echo "Creating S3 bucket..."

aws --endpoint-url=http://localhost:4566 \
s3 mb s3://image-bucket || true

echo "Creating DynamoDB table..."

aws --endpoint-url=http://localhost:4566 dynamodb create-table \
    --table-name images-table \
    --attribute-definitions \
        AttributeName=image_id,AttributeType=S \
    --key-schema \
        AttributeName=image_id,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST || true

echo "Setup completed successfully!"