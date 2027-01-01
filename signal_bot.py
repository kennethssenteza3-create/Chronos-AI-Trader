import os
import requests
import yfinance as yf
import pandas as pd

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


MARKETS = {
    "EURUSD": "EURUSD=X",
    "GOLD": "XAUUSD=X",
    "BTCUSD": "BTC-USD"
}


def calculate_rsi(data, period=14):
    change = data.diff()
    gain = change.clip(lower=0).rolling(period).mean()
    loss = -change.clip(upper=0).rolling(period).mean()
    rs = gain / loss.replace(0, float("nan"))
    return 100 - (100 / (1 + rs))

def analyse(name, ticker):
    data = yf.download(
        ticker,
        period="30d",
        interval="15m",
        progress=False,
        auto_adjust=True
    )

    if data.empty or len(data) < 200:
        return f"{name}: Insufficient market data."

    close = data["Close"]

    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]

    ema50 = close.ewm(span=50, adjust=False).mean().iloc[-1]
    ema200 = close.ewm(span=200, adjust=False).mean().iloc[-1]
    rsi = calculate_rsi(close).iloc[-1]
    price = close.iloc[-1]

    if ema50 > ema200 and rsi > 50:
        signal = "BUY"
    elif ema50 < ema200 and rsi < 50:
        signal = "SELL"
    else:
        signal = "WAIT"

    return (
        f"{name}\n"
        f"Price: {price:.4f}\n"
        f"EMA 50: {ema50:.4f}\n"
        f"EMA 200: {ema200:.4f}\n"
        f"RSI: {rsi:.2f}\n"
        f"Signal: {signal}\n"
    )

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(
        url,
        json={"chat_id": CHAT_ID, "text": message},
        timeout=20
    ).raise_for_status()

def main():
    if not TOKEN or not CHAT_ID:
        raise ValueError("Telegram credentials are missing.")

    results = ["CHRONOS AI TRADER\n15-minute market analysis\n"]

    for name, ticker in MARKETS.items():
        try:
            results.append(analyse(name, ticker))
        except Exception as error:
            results.append(f"{name}: Analysis unavailable.")

    send_telegram("\n".join(results))

if __name__ == "__main__":
    main()
