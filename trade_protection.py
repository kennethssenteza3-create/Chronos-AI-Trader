# ==================================
# CHRONOS AI TRADER
# TRADE PROTECTION SYSTEM
# ==================================

import MetaTrader5 as mt5

MAX_OPEN_TRADES = 3
DAILY_LOSS_LIMIT = 2.0

# Track last traded candle
last_trade_candle = {}


def get_open_trades():

    positions = mt5.positions_get()

    if positions is None:
        return 0

    return len(positions)


def can_trade(symbol, candle_time):

    positions = mt5.positions_get()

    if positions is None:
        positions = []

    # Maximum open positions
    if len(positions) >= MAX_OPEN_TRADES:
        print("Maximum trades reached")
        return False

    # One position per symbol
    for position in positions:

        if position.symbol == symbol:
            print("Already trading this symbol")
            return False

    # Prevent repeated trades on same candle
    if last_trade_candle.get(symbol) == candle_time:
        print("Already traded this candle")
        return False

    return True


def record_trade(symbol, candle_time):

    last_trade_candle[symbol] = candle_time


if __name__ == "__main__":

    print("Chronos Trade Protection Ready")
