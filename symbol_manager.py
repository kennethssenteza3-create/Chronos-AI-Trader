import MetaTrader5 as mt5

MARKETS = {
    "EURUSD": ["EURUSD"],
    "XAUUSD": ["XAUUSD", "XAUUSDm"],
    "BTCUSD": ["BTCUSD", "BTCUSDm"]
}


def find_symbol(market):

    possible_symbols = MARKETS.get(market, [])

    for symbol in possible_symbols:

        info = mt5.symbol_info(symbol)

        if info is not None:

            if not info.visible:
                mt5.symbol_select(symbol, True)

            print("Found:", symbol)
            return symbol

    print("Symbol unavailable:", market)

    return None


if __name__ == "__main__":

    if mt5.initialize():

        for market in MARKETS:
            find_symbol(market)

        mt5.shutdown()

    else:
        print("MT5 connection failed")
