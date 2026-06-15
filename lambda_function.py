from main import run_pipeline
from src.db import create_table

def lambda_handler(event, context):
    try:
        # Create table if it doesn't exist
        create_table()

        # Run full pipeline
        run_pipeline()

        return {
            "statusCode": 200,
            "body": "News pipeline executed successfully"
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": str(e)
        }