import argparse
import logging 
from extract import extract_data
from transform import transform_data
from load import load_data

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s -%(message)s"
)


def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--date",
        type=str,
        help="Date for the pipeline (format: YYYY-MM-DD)"
    )

    return parser.parse_args()  
    


def run_pipeline(date=None):
    try: 
        logging.info("Starting Pipeline...")
        
        data = extract_data()
        logging.info("Data extracted successfully")

        df = transform_data(data)
        logging.info("Data transformed successfully")

        load_data(df, date)
        logging.info("Data loaded successfully")

        logging.info("Pipeline executed successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    args = get_args()
    run_pipeline(date=args.date)