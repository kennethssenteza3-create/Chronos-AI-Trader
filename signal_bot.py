import os
import requests
import yfinance as yf
import pandas as pd

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

MARKETS = {
    "EURUSD": "EURUSD=X",
    "GOLD": "GC=F",
    "BTCUSD": "BTC-USD"
}

def analyse(name, ticker):
    data = yf.Ticker(ticker).history(
        period="60d",
        interval="1h"
    )

    if data.empty or len(data) < 200:
        return f"{name}: Insufficient market data."

    close = data["Close"]
    high = data["High"]
    low = data["Low"]

    ema50 = close.ewm(span=50, adjust=False).mean()
    ema200 = close.ewm(span=200, adjust=False).mean()

    change = close.diff()
    gain = change.clip(lower=0).rolling(14).mean()
    loss = -change.clip(upper=0).rolling(14).mean()

    rs = gain / loss.replace(0, float("nan"))
    rsi = 100 - (100 / (1 + rs))

    previous_close = close.shift(1)

    tr = pd.concat([
        high - low,
        (high - previous_close).abs(),
        (low - previous_close).abs()
    ], axis=1).max(axis=1)

    atr = tr.rolling(14).mean()

    price = float(close.iloc[-1])
    fast = float(ema50.iloc[-1])
    slow = float(ema200.iloc[-1])
    strength = float(rsi.iloc[-1])
    volatility = float(atr.iloc[-1])

    confidence = min(95, int(50 + abs(fast - slow) / price * 1000))

    support = float(low.tail(50).min())
    resistance = float(high.tail(50).max())

    if fast > slow and 50 < strength < 70:
        signal = "BUY"
        trend = "BULLISH"
        entry = price
        stop = entry - (1.5 * volatility)
        target = entry + (3 * volatility)

    elif fast < slow and 30 < strength < 50:
        signal = "SELL"
        trend = "BEARISH"
        entry = price
        stop = entry + (1.5 * volatility)
        target = entry - (3 * volatility)

    else:
        signal = "WAIT"
        trend = "NEUTRAL"
        entry = price
        stop = None
        target = None
        
    entry_text = f"{entry:.5f}" if entry is not None else "N/A"
    stop_text = f"{stop:.5f}" if stop is not None else "N/A"
    target_text = f"{target:.5f}" if target is not None else "N/A"

    result = (
        f"CHRONOS AI TRADER\n"
        f"1-HOUR MARKET ANALYSIS\n\n"
        f"{market}\n"
        f"Signal: {signal}\n"
        f"Trend: {trend}\n"
        f"Confidence: {confidence}%\n"
        f"Entry: {entry_text}\n"
        f"Stop Loss: {stop_text}\n"
        f"Take Profit: {target_text}\n"
        f"Market price: {price:.5f}\n"
        f"RSI: {strength:.2f}\n"
        f"Support: {support:.5f}\n"
        f"Resistance: {resistance:.5f}\n\n"
        )

    if signal != "WAIT":
        result += (
            f"Entry: {entry:.5f}\n"
            f"Stop Loss: {stop:.5f}\n"
            f"Take Profit: {target:.5f}\n"
            f"Risk Reward: 1:2\n"
        )

    return result

def main():
    if not TOKEN or not CHAT_ID:
        raise ValueError("Telegram credentials missing.")

    messages = ["CHRONOS AI TRADER\n1-HOUR MARKET ANALYSIS"]

    for name, ticker in MARKETS.items():
        try:
            messages.append(analyse(name, ticker))
        except Exception:
            messages.append(f"{name}: Analysis unavailable.")

    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={
            "chat_id": CHAT_ID,
            "text": "\n".join(messages)
        },
        timeout=20
    )

    response.raise_for_status()

if __name__ == "__main__":
    main()
