**Project Overview**

--->The **Automated ETL Pipeline Project** is a production-style data engineering solution that extracts stock market data of S&P 500 companies, performs financial transformations,
and loads the processed data into a MySQL database.

--->The pipeline is fully automated and scheduled to run daily at 10:00 AM (Windows Task Scheduler).
--->This project demonstrates real-world ETL implementation including:
        Data extraction from external APIs
        Financial indicator computation (RSI & ATR)
        Data transformation and feature engineering
        Automated database loading
        Logging and error handling
        Scheduled execution

ARCHITECTURE:
                  
                  
                  yFinance API
                        │
                      
                  Extract Layer
                (extract.py)
                        │
                        
                 Transform Layer
                 (transform.py)
               - Data Cleaning
               - RSI Calculation
               - ATR Calculation
         
                        │
                        
                    Load Layer
                   (load.py)
               - INSERT IGNORE
               - Prevent Duplicates
                        │
                        ▼
                  MySQL Database
               stockmarketdb.stock_data

**Tech Stack**

Language: Python 3.14
Development Environment: Jupyter Notebook
Database: MySQL 8.0
Operating System: Windows

**ETL Process Breakdown**

1.  **Extract (extract.py)**

Fetches stock data for S&P 500 companies

Retrieves OHLCV data

Stores raw extracted data in .csv format inside the backup/ folder

2. **Transform (transform.py)**

Data transformation includes:

Dropping unnecessary columns

Creating derived features:

Price Change

Percentage Change

Status (Gain/Loss)

Volume Status

RSI (14-period Relative Strength Index)

ATR (14-period Average True Range)

Date feature extraction:

Date_no

Month

Year

Intermediate transformed files stored in transformed/ folder

3. **Load (load.py)**

Loads transformed data into MySQL

Uses:

INSERT IGNORE INTO stock_data

Prevents duplicate records

Appends only new data daily

Adds load_timestamp for tracking ingestion time

**Automation**
  The pipeline is fully automated using:
    etl_automation.bat
    Windows Task Scheduler
**Execution Time:**
    Daily at 10:00 AM
    The .bat file:
    --->Executes main.py
    --->Redirects output logs to etl_log.txt
  
**Logging & Error Handling**

Entire execution is logged in etl_log.txt
Structured using try-except-finally
**Captures:**
    API errors
    Database errors
    Runtime exceptions
    Ensures pipeline reliability and traceability
