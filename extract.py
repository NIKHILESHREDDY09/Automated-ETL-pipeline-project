import yfinance as yf
import pandas as pd
from datetime import datetime
import os
def get_sp500_tickers():
    import requests
    import pandas as pd
    from io import StringIO

    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    # Convert HTML text into file-like object
    html_data = StringIO(response.text)

    tables = pd.read_html(html_data)
    df = tables[0]

    tickers = df['Symbol'].str.replace('.', '-', regex=False).tolist()
    return tickers


def extract_stock_data(tickers):
    """Downloads data for each ticker and returns a combined DataFrame."""
    all_data = []
    print(f"Starting extraction for {len(tickers)} stocks...")
    
    # tqdm creates the progress bar
    for ticker in tickers:
        try:
            # period="1d" gets the most recent data; "max" gets all history
            stock = yf.Ticker(ticker)
            df = stock.history(period="6mo") 
            
            if not df.empty:
                df['Ticker'] = ticker
                all_data.append(df)
        except Exception as e:
            print(f"\n[Error] Could not download {ticker}: {e}")
            continue
            
    if all_data:
        final_df = pd.concat(all_data)
        # Reset index to turn 'Date' into a column
        final_df = final_df.reset_index()
        return final_df
    return pd.DataFrame()

def save_backup(df):
    """Saves the extracted data to a CSV with a timestamp."""
    if not os.path.exists('backups'):
        os.makedirs('backups')
        
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"backups/sp500_extract_{timestamp}.csv"
    df.to_csv(filename, index=False)
    print(f" Extraction complete. Backup saved to: {filename}")
    return filename

def run_extraction():
    """Main extraction function"""
    print("\n" + "="*60)
    print("PHASE 1: EXTRACTION")
    print("="*60)
    
    symbols = get_sp500_tickers()
    raw_data = extract_stock_data(symbols)
    
    if not raw_data.empty:
        filename = save_backup(raw_data)
        return filename
    else:
        print(" No data extracted")
        return None

if __name__ == "__main__":
    run_extraction()