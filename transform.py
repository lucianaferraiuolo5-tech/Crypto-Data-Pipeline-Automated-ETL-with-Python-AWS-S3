import pandas as pd

def transform_data(data):
    df = pd.DataFrame(data).T
    df.reset_index(inplace=True)
    df.columns = ["crypto","price_usd"]
    
    return df