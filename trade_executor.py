# ==================================
# CHRONOS AI TRADER
# TRADE EXECUTION MODULE
# DEMO TESTING ONLY
# ==================================

import MetaTrader5 as mt5


def execute_trade(symbol, signal, lot=0.01):

    if signal == "WAIT":
        print("No trade signal")
        return

    tick = mt5.symbol_info_tick(symbol)
    info = mt5.symbol_info(symbol)

    if tick is None or info is None:
        print("Market data unavailable")
        return

    if signal == "BUY":
        order_type = mt5.ORDER_TYPE_BUY
        price = tick.ask
        sl = price - 300 * info.point
        tp = price + 600 * info.point

    elif signal == "SELL":
        order_type = mt5.ORDER_TYPE_SELL
        price = tick.bid
        sl = price + 300 * info.point
        tp = price - 600 * info.point

    else:
        print("Invalid signal")
        return

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": order_type,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 20261231,
        "comment": "Chronos AI Trader",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    if result is None:
        print("Order failed:", mt5.last_error())
    elif result.retcode == mt5.TRADE_RETCODE_DONE:
        print("Trade executed successfully")
        print("Ticket:", result.order)
    else:
        print("Order rejected:", result.retcode)


if __name__ == "__main__":
    print("Chronos Trade Executor ready")
    print("Do not run on a live account before testing.")
