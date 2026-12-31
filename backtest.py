# ==================================
# CHRONOS AI TRADER
# HISTORICAL BACKTESTING ENGINE
# ==================================

import pandas as pd


def run_backtest(file_path):

    df = pd.read_csv(file_path)

    required = ["close"]

    for column in required:
        if column not in df.columns:
            print("Missing market price data")
            return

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

    df = df.dropna().reset_index(drop=True)

    balance = 1000
    initial_balance = balance

    wins = 0
    losses = 0

    for i in range(1, len(df)):

        previous = df.iloc[i - 1]
        current = df.iloc[i]

        signal = "WAIT"

        if previous["EMA50"] > previous["EMA200"] and 50 < previous["RSI"] < 70:
            signal = "BUY"

        elif previous["EMA50"] < previous["EMA200"] and 30 < previous["RSI"] < 50:
            signal = "SELL"

        if signal == "WAIT":
            continue

        entry = previous["close"]
        exit_price = current["close"]

        if signal == "BUY":
            change = (exit_price - entry) / entry

        else:
            change = (entry - exit_price) / entry

        # Illustrative 0.25% risk per trade
        risk = balance * 0.0025

        result = risk * (change / 0.005)

        balance += result

        if result > 0:
            wins += 1

        elif result < 0:
            losses += 1

    total_trades = wins + losses

    print("\nCHRONOS BACKTEST RESULTS")
    print("------------------------")
    print("Starting balance:", initial_balance)
    print("Ending balance:", round(balance, 2))
    print("Total trades:", total_trades)
    print("Winning trades:", wins)
    print("Losing trades:", losses)

    if total_trades:
        print(
            "Win rate:",
            round(wins / total_trades * 100, 2),
            "%"
        )


if __name__ == "__main__":

    print("Chronos Backtesting Engine")
    print("Provide historical MT5 price data as CSV.")
