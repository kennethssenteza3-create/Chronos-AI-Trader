# ==================================
# CHRONOS AI TRADER
# SIGNAL ALERT SYSTEM
# ==================================

from datetime import datetime


def create_alert(
    symbol,
    signal,
    entry,
    stop_loss,
    take_profit,
    rsi
):

    print("\n================================")
    print("       CHRONOS AI ALERT")
    print("================================")

    print("Time:", datetime.now())
    print("Market:", symbol)
    print("Signal:", signal)
    print("Entry:", round(entry, 5))
    print("Stop Loss:", round(stop_loss, 5))
    print("Take Profit:", round(take_profit, 5))
    print("RSI:", round(rsi, 2))

    print("--------------------------------")

    if signal == "BUY":
        print("Recommendation: BUY opportunity")

    elif signal == "SELL":
        print("Recommendation: SELL opportunity")

    else:
        print("Recommendation: WAIT")

    print("Manual approval required.")
    print("No automatic trade execution.")
    print("================================")


if __name__ == "__main__":

    create_alert(
        "XAUUSD",
        "BUY",
        4300.00,
        4290.00,
        4320.00,
        58.5
    )
