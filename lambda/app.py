import logging
import boto3
from io import BytesIO
from PIL import Image
import os

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info(f"event: {event}")
    logger.info(f"context: {context}")
    
    bucket = event["Records"][0]["s3"]["bucket"]["name"]
    key = event["Records"][0]["s3"]["object"]["key"]

    thumbnail_bucket = "cp-thumbnail-image-bucket-123"  # 👈 use your actual bucket name
    thumbnail_name, thumbnail_ext = os.path.splitext(key)
    
    # normalize extension (lowercase, without dot)
    ext = thumbnail_ext.lower().replace(".", "")
    
    # Default: keep same extension, fallback to jpg
    if ext in ["jpg", "jpeg"]:
        output_format = "JPEG"
        content_type = "image/jpeg"
        thumbnail_key = f"{thumbnail_name}_thumbnail.jpg"
    elif ext == "png":
        output_format = "PNG"
        content_type = "image/png"
        thumbnail_key = f"{thumbnail_name}_thumbnail.png"
    else:
        output_format = "JPEG"
        content_type = "image/jpeg"
        thumbnail_key = f"{thumbnail_name}_thumbnail.jpg"

    logger.info(f"Source: {bucket}/{key}, Output: {thumbnail_bucket}/{thumbnail_key}, Format: {output_format}")

    s3_client = boto3.client("s3")

    # Load and open image from S3
    file_byte_string = s3_client.get_object(Bucket=bucket, Key=key)["Body"].read()
    img = Image.open(BytesIO(file_byte_string))
    logger.info(f"Size before compression: {img.size}, mode: {img.mode}")

    # Generate thumbnail
    img.thumbnail((500, 500), Image.LANCZOS)
    logger.info(f"Size after compression: {img.size}")

    # Convert modes if necessary
    if output_format == "JPEG" and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    # Save to buffer
    buffer = BytesIO()
    img.save(buffer, output_format, quality=85)
    buffer.seek(0)
    
    # Upload to S3
    sent_data = s3_client.put_object(
        Bucket=thumbnail_bucket,
        Key=thumbnail_key,
        Body=buffer,
        ContentType=content_type
    )

    if sent_data["ResponseMetadata"]["HTTPStatusCode"] != 200:
        raise Exception(f"Failed to upload thumbnail {thumbnail_key} to bucket {thumbnail_bucket}")

    return event
