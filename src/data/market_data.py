import yfinance as yf

def load_stock_data(symbol):
    return yf.download(symbol, period='1y')
