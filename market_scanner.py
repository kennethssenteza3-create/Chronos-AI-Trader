# ==================================
# CHRONOS AI TRADER
# AUTOMATIC MARKET SCANNER
# ==================================

import MetaTrader5 as mt5
import pandas as pd

from ai_signals import generate_signal

SYMBOLS = ["EURUSD", "XAUUSD", "BTCUSD"]


def scan_market(symbol):

    rates = mt5.copy_rates_from_pos(
        symbol,
        mt5.TIMEFRAME_M15,
        0,
        250
    )

    if rates is None or len(rates) < 200:
        print(f"{symbol}: Market data unavailable")
        return

    df = pd.DataFrame(rates)

    df["EMA50"] = df["close"].ewm(
        span=50,
        adjust=False
    ).mean()

    df["EMA200"] = df["close"].ewm(
        span=200,
        adjust=False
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

    print("\n======================")
    print("CHRONOS MARKET SCANNER")
    print("======================")

    print("Market:", symbol)
    print("Price:", latest["close"])
    print("RSI:", round(latest["RSI"], 2))
    print("Signal:", signal)


def main():

    if not mt5.initialize():
        print("MT5 connection failed")
        return

    try:
        for symbol in SYMBOLS:

            info = mt5.symbol_info(symbol)

            if info is None:
                print(symbol, "not available on broker")
                continue

            if not info.visible:
                mt5.symbol_select(symbol, True)

            scan_market(symbol)

    finally:
        mt5.shutdown()


if __name__ == "__main__":
    main()
