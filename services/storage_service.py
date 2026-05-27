import logging

import boto3
from botocore.exceptions import ClientError


logger = logging.getLogger(__name__)


s3_client = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

BUCKET_NAME = "image-bucket"


def upload_file(file, filename):

    try:
        s3_client.upload_fileobj(
            file,
            BUCKET_NAME,
            filename
        )

        s3_path = (
            f"s3://{BUCKET_NAME}/{filename}"
        )

        logger.info(
            "Successfully uploaded file=%s",
            filename
        )

        return s3_path

    except ClientError as error:

        logger.error(
            "Failed to upload file=%s : %s",
            filename,
            error
        )

        raise


def generate_download_url(filename):

    try:
        url = s3_client.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": BUCKET_NAME,
                "Key": filename
            },
            ExpiresIn=3600
        )

        logger.info(
            "Generated download URL for file=%s",
            filename
        )

        return url

    except ClientError as error:

        logger.error(
            "Failed to generate download URL for file=%s : %s",
            filename,
            error
        )

        raise


def delete_file(filename):

    try:
        s3_client.delete_object(
            Bucket=BUCKET_NAME,
            Key=filename
        )

        logger.info(
            "Successfully deleted file=%s",
            filename
        )

        return True

    except ClientError as error:

        logger.error(
            "Failed to delete file=%s : %s",
            filename,
            error
        )

        raise