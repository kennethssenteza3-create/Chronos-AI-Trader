# ==================================
# CHRONOS AI TRADER V1
# MAIN PROGRAM
# ==================================

import time
import pandas as pd
import MetaTrader5 as mt5

from ai_signals import generate_signal

SYMBOLS = ["EURUSD", "XAUUSD", "BTCUSD"]
TIMEFRAME = mt5.TIMEFRAME_M15
BOT_NAME = "Chronos AI Trader"


def analyze_market(symbol):

    rates = mt5.copy_rates_from_pos(
        symbol, TIMEFRAME, 0, 250
    )

    if rates is None or len(rates) < 200:
        print(f"{symbol}: Not enough market data")
        return

    df = pd.DataFrame(rates)

    df["EMA50"] = df["close"].ewm(
        span=50, adjust=False
    ).mean()

    df["EMA200"] = df["close"].ewm(
        span=200, adjust=False
    ).mean()

    delta = df["close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    df["RSI"] = 100 - (100 / (1 + rs))

    latest = df.iloc[-2]

    signal = generate_signal(
        latest["EMA50"],
        latest["EMA200"],
        latest["RSI"]
    )

    print(f"\nMarket: {symbol}")
    print(f"Price: {latest['close']}")
    print(f"EMA50: {latest['EMA50']}")
    print(f"EMA200: {latest['EMA200']}")
    print(f"RSI: {latest['RSI']}")
    print(f"Signal: {signal}")


def main():

    print(BOT_NAME)
    print("Connecting to MT5...")

    if not mt5.initialize():
        print("Connection failed:", mt5.last_error())
        return

    account = mt5.account_info()

    if account is None:
        print("Account information unavailable")
        mt5.shutdown()
        return

    if account.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("SAFETY STOP: Demo account required.")
        mt5.shutdown()
        return

    print("Demo account verified")
    print("Balance:", account.balance)

    try:
        while True:
            for symbol in SYMBOLS:
    analyze_market(symbol)
            print("Waiting 15 minutes...")
            time.sleep(900)

    except KeyboardInterrupt:
        print("Bot stopped")

    finally:
        mt5.shutdown()


if __name__ == "__main__":
    main()
