
import boto3

from app.core.config import settings


def create_b2_client():
    """Create an S3-compatible client for Backblaze B2."""

    return boto3.client(
        "s3",
        endpoint_url=settings.b2_endpoint_url,
        aws_access_key_id=settings.b2_key_id,
        aws_secret_access_key=settings.b2_application_key.get_secret_value(),
        region_name=settings.b2_region,
    )
