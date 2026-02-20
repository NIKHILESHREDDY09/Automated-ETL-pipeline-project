import pandas as pd
import numpy as np
import mysql.connector
from mysql.connector import Error
from datetime import datetime
def load_csv():
    import os
    transformed_folder = 'transformed'
    files = [f for f in os.listdir(transformed_folder) if f.startswith('sp500_transformed_')]
    if not files:
        raise FileNotFoundError('No files found...')
    latest_file = sorted(files)[-1]
    file_path = os.path.join(transformed_folder,latest_file)
    print(f"loading {latest_file}")
    df = pd.read_csv(file_path)
    print(f"loaded {len(df)} rows from {latest_file}")
    return df
def create_connection():
    try:
        connection = mysql.connector.connect(
            host = 'localhost',
            database = 'stockmarketdb',
            user = 'root',
            password = '2005@nikki')
        if connection.is_connected():
            print("Successfully connected to MySQL database")
            return connection
    except Error as e:
        print(f"Error in connecting to MySQL: {e}")
        return None
def load_to_MySQL(df,connection):
    cursor = connection.cursor()
    insert_query = """ INSERT IGNORE INTO stock_data( Date,
    Open,High,Low,Close,Volume,Dividends,Stock_Splits,Ticker,Price_change,Status,Percent_change,Date_no,Month,Year,vol_status,delta,gain,
    loss,avg_gain,avg_loss,RSI,prev_close,ATR) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) """
    try:
        df = df.replace({np.nan:None})
        records = df[['Date','Open','High','Low','Close','Volume','Dividends','Stock Splits','Ticker','Price_change','Status','%_change','Date_no',
                     'Month','Year','vol_status','delta','gain','loss','avg_gain','avg_loss','RSI','prev_close','ATR']].values.tolist()
        batch_size=1000
        total_records = len(records)
        for i in range(0,total_records,batch_size):
            batch = records[i:i + batch_size]
            cursor.executemany(insert_query,batch)
            connection.commit()
            print(f" Inserted {min(i + batch_size, total_records)}/{total_records} records")
        print(f"\n successfully inserted {total_records} records into MySQL")
        return True
    except Error as e:
        print(f"error in inserting data {e}")
        connection.rollback()
        return False
    finally:
        cursor.close()
def verify(connection):
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM stock_data")
        count=cursor.fetchone()[0]
        print(f"total no.of rows in stock_data table are {count}")
    except Error as e:
        print(f"error in verifying the data {e}")
    finally:
        cursor.close()
def run_loading():
    print("\n" + "="*60)
    print("PHASE 3: LOADING")
    print("="*60)
    
    df = load_csv()
    con = create_connection()
    
    if not con:
        print(" Unable to connect to database")
        return False
    
    success = load_to_MySQL(df, con)
    if success:
        verify(con)
    
    con.close()
    print(" Database connection closed")
    return success

if __name__ == "__main__":
    run_loading()