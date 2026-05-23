import yfinance as yf

def fetch_index_data(symbol="^NSEI", period="6mo", interval="1d"):
    df = yf.download(symbol, period=period, interval=interval, auto_adjust=True)
    df.dropna(inplace=True)
    return df

def fetch_vix():
    df = yf.download("^INDIAVIX", period="3mo", interval="1d", auto_adjust=True)
    df.dropna(inplace=True)
    return df