import boto3
import os
import io 
import logging
from dotenv import load_dotenv
from datetime import datetime


# cargar variables de entorno
load_dotenv()

def load_data(df, date=None):
    try:
        today = date  if date else datetime.now().srtftime("%Y-%m-%d")

        bucket_name = os.getenv("BUCKET_NAME")
        
        if not bucket_name:
            raise ValueError("BUCKET_NAME not found in evironment variables")
        
        s3_key = f"crypto/{today}/crypto_prices.csv"
        
        buffer = io.StringIO()
        df.to_csv(buffer, index=False)
        buffer.seek(0) 
        
        s3 = boto3.client("s3")
        s3.put_object(
            Bucket=bucket_name,
            key=s3_key,
            Body=buffer.getvalue(),
            ContentType="text/csv"
        )   
        
        logging.info(f"File uploaded to S3: {s3_key}")
    
    except ValueError as e:
        logging.error(f"Configuration error: {e}")
        raise
    
    except Exception as e:
        logging.error(f"Error uploading to S3: {e}")
        raise
    