import logging

import boto3
from botocore.exceptions import ClientError
from boto3.dynamodb.conditions import Attr


logger = logging.getLogger(__name__)


dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

table = dynamodb.Table("images-table")


def save_image_metadata(metadata):

    try:
        table.put_item(Item=metadata)

        logger.info(
            "Successfully saved metadata for image_id=%s",
            metadata.get("image_id")
        )

        return metadata

    except ClientError as error:

        logger.error(
            "Failed to save image metadata: %s",
            error
        )

        raise


def get_all_images():

    try:
        response = table.scan()

        return response.get("Items", [])

    except ClientError as error:

        logger.error(
            "Failed to fetch all images: %s",
            error
        )

        raise


def filter_images(uploaded_by=None, image_type=None):

    try:
        filter_expression = None

        if uploaded_by:
            filter_expression = Attr(
                "uploaded_by"
            ).eq(uploaded_by)

        if image_type:

            image_filter = Attr(
                "image_type"
            ).eq(image_type)

            if filter_expression:
                filter_expression = (
                    filter_expression & image_filter
                )
            else:
                filter_expression = image_filter

        if filter_expression:
            response = table.scan(
                FilterExpression=filter_expression
            )
        else:
            response = table.scan()

        return response.get("Items", [])

    except ClientError as error:

        logger.error(
            "Failed to filter images: %s",
            error
        )

        raise


def get_image_by_id(image_id):

    try:
        response = table.get_item(
            Key={
                "image_id": image_id
            }
        )

        return response.get("Item")

    except ClientError as error:

        logger.error(
            "Failed to fetch image_id=%s : %s",
            image_id,
            error
        )

        raise


def delete_image_metadata(image_id):

    try:
        table.delete_item(
            Key={
                "image_id": image_id
            }
        )

        logger.info(
            "Successfully deleted metadata for image_id=%s",
            image_id
        )

        return True

    except ClientError as error:

        logger.error(
            "Failed to delete metadata for image_id=%s : %s",
            image_id,
            error
        )

        raise