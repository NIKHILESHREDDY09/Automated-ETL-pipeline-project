create database stockmarketDB;
use stockmarketDB;
CREATE TABLE stock_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Date DATETIME,
    Open FLOAT,
    High FLOAT,
    Low FLOAT,
    Close FLOAT,
    Volume BIGINT,
    Dividends FLOAT,
    Stock_Splits FLOAT,
    Ticker VARCHAR(10),
    Price_change FLOAT,
    Status VARCHAR(10),
    Percent_change FLOAT,
    Date_no INT,
    Month INT,
    Year INT,
    vol_status VARCHAR(20),
    delta FLOAT,
    gain FLOAT,
    loss FLOAT,
    avg_gain FLOAT,
    avg_loss FLOAT,
    RSI FLOAT,
    prev_close FLOAT,
    ATR FLOAT,
    load_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
show databases;
show tables;
describe stock_data;
SELECT count(*) AS number_of_columns
FROM information_schema.columns
WHERE table_name = 'stock_data';
select * from stock_data;
select count(*) as total_records from stock_data;
select min(Date) as earliest_date , MAX(Date) as latest_date from stock_data;
select count(distinct Ticker) as unique_stocks from stock_data;
select ticker, date, close, RSI, ATR, status from stock_data where RSI is not null limit 10;
show tables;
describe stock_data;
select * from stock_data;
select max(date) from stock_data;
alter table stock_data
add constraint unique_stock_date_ticker
Unique(date,ticker);
describe stock_data;


SELECT 
    CONSTRAINT_NAME, 
    COLUMN_NAME
FROM 
    INFORMATION_SCHEMA.KEY_COLUMN_USAGE
WHERE 
    TABLE_NAME = 'stock_data'
    AND TABLE_SCHEMA = 'stockmarketdb';
select max(date) from stock_data;
truncate table stock_data;
select * from stock_data;
TRUNCATE TABLE stock_data;
select count(*)  from stock_data;
select max(date) from stock_data;
select * from stock_data order by date desc;
select count(*) from stock_data;
select max(date) from stock_data;
select * from stock_data;
select max(date) from stock_data;
select count(date) from stock_data where ATR is null; 
select date from stock_data where ATR is null;
select * from stock_data where date = '2026-02-19 10:30:00';
select max(date) from stock_data;
