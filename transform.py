import pandas as pd
import os
from datetime import datetime
def load_latest_extract():
    backup_folder = "backups"
    files = [f for f in os.listdir(backup_folder) if f.startswith('sp500_extract_')]
    if not files:
        raise FileNotFoundError("No extraction files found!")
    latest_file = sorted(files)[-1]
    file_path = os.path.join(backup_folder,latest_file)
    data=pd.read_csv(file_path)
    return data
def transform_data(data):
    import pandas as pd
    import numpy as np
    data['Date']=pd.to_datetime(data['Date'], utc = True)
    data[['Open','High','Low','Close','Volume','Dividends','Stock Splits']] = data[['Open','High','Low','Close','Volume','Dividends','Stock Splits']].round(2)
    data['Price_change'] = data['Close']-data['Open']
    data['Status'] = np.where(data['Price_change']>0,'Profit','Loss')
    data['%_change'] = data['Price_change']/data['Open']*100
    data['%_change']=data['%_change'].round(2)
    data['Date_no'] = data['Date'].dt.day
    data['Month']= data['Date'].dt.month
    data['Year']=data['Date'].dt.year
    median_vol = data['Volume'].median()
    data['vol_status'] = data['Volume'].apply(lambda x: 'High' if x > median_vol else 'Low')
    data['delta']=data['Close'].diff()
    data['gain'] = data['delta'].clip(lower=0)
    data['loss'] = -data['delta'].clip(upper=0)
    data[['delta','gain','loss']] = data[['delta','gain','loss']].fillna(0)
    data['avg_gain'] = data['gain'].rolling(window=14).mean().round(2)
    data['avg_loss'] = data['loss'].rolling(window=14).mean().round(2)
    data['RS'] = data['avg_gain']/data['avg_loss']
    data['RSI'] = 100 - (100/(1+data['RS']))
    data['prev_close'] = data['Close'].shift(1)
    data['tr1']=data['High']-data['Low']
    data['tr2']=data['High']-data['prev_close']
    data['tr3']=data['Low']-data['prev_close']
    data['True_range']=data[['tr1','tr2','tr3']].max(axis=1)
    data['ATR']=data['True_range'].rolling(window=14).mean()
    data.drop(['tr1','tr2','tr3','True_range','RS'],axis=1,inplace=True,errors = 'ignore')
    print(f"transformation complete! final records:{len(data)}")
    return data
def save_transformed_data(data):
    import os
    from datetime import datetime
    if not os.path.exists('transformed'):
        os.makedirs('transformed')
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename=f"transformed/sp500_transformed_{timestamp}.csv"
    data.to_csv(filename, index=False)
    print(f" Transformed data saved: {filename}")
    print(f"Ready for SQL Server!")
    return filename
def run_transformation():
    raw_data = load_latest_extract()
    transformeddata = transform_data(raw_data)
    filename = save_transformed_data(transformeddata)
    return filename
if __name__=="__main__":
    run_transformation()