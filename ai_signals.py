# ==================================
# CHRONOS AI TRADER
# AI SIGNAL GENERATOR
# ==================================

def generate_signal(ema50, ema200, rsi):

    # BUY CONDITIONS
    if ema50 > ema200 and 50 < rsi < 70:
        return "BUY"

    # SELL CONDITIONS
    elif ema50 < ema200 and 30 < rsi < 50:
        return "SELL"

    # NO TRADE
    else:
        return "WAIT"


def main():

    # Example market values
    ema50 = 1.1050
    ema200 = 1.1000
    rsi = 60

    signal = generate_signal(ema50, ema200, rsi)

    print("Chronos AI Signal:", signal)


if __name__ == "__main__":
    main()
