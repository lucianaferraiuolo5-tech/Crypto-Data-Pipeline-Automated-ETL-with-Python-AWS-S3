# Crypto Data Pipeline — Automated ETL with Python & AWS S3

An automated ETL pipeline that extracts real-time cryptocurrency market data from the CoinGecko API, transforms it using Python and Pandas, and loads the processed data into AWS S3 for storage and analysis.

---

## Architecture

```
CoinGecko API → Extract → Transform → Load → AWS S3
```

---

## Features

- Automated data extraction from CoinGecko public API (Bitcoin & Ethereum)
- Data transformation and normalization with Pandas
- Cloud storage in AWS S3 organized by date
- In-memory buffer upload (no local disk dependency)
- Structured logging for monitoring and debugging
- Secure credential management with environment variables
- Scheduled execution with Windows Task Scheduler

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| Data Processing | Pandas |
| Cloud Storage | AWS S3 (boto3) |
| API | CoinGecko REST API |
| Scheduling | Windows Task Scheduler |
| Environment | python-dotenv |

---

## Project Structure

```
crypto_pipeline/
│
├── extract.py          # Fetches data from CoinGecko API
├── transfrom.py        # Cleans and transforms raw data
├── load.py             # Uploads processed data to AWS S3
├── main.py             # Orchestrates the pipeline execution
├── run_pipeline.bat    # Windows automation script
├── requirements.txt    # Project dependencies
└── .env                # Environment variables (not included in repo)
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/lucianaferraiuolo5-tech/crypto_pipeline.git
cd crypto_pipeline
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux / Mac
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```
BUCKET_NAME=your-s3-bucket-name
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_DEFAULT_REGION=your-region
```

### 5. Run the pipeline

```bash
python main.py
```

Or with a specific date:

```bash
python main.py --date 2026-05-12
```

---

## Automation

This pipeline is scheduled to run automatically using **Windows Task Scheduler** via `run_pipeline.bat`.

For Linux/Mac users, you can automate with **cron**:

```bash
crontab -e
# Add this line to run daily at 8am:
0 8 * * * /path/to/venv/bin/python /path/to/main.py
```

---

## Output

Data is stored in S3 with the following structure:

```
s3://your-bucket/
└── crypto/
    └── YYYY-MM-DD/
        └── crypto_prices.csv
```

---

## Skills Demonstrated

- ETL pipeline design and implementation
- Cloud storage integration (AWS S3)
- API consumption and data extraction
- Data transformation with Pandas
- Secure credential management
- Pipeline automation and scheduling
- Structured logging and error handling

---

## Author

**Luciana Ferraiuolo**
[LinkedIn](https://www.linkedin.com/in/luciana-ferraiuolo-947b61234/) • [GitHub](https://github.com/lucianaferraiuolo5-tech)
