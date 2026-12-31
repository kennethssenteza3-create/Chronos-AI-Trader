# ==================================
# CHRONOS AI TRADER
# MT5 CONNECTOR
# ==================================

import MetaTrader5 as mt5


def connect_mt5():

    if not mt5.initialize():
        print("MT5 connection failed")
        print(mt5.last_error())
        return False

    print("Connected to MetaTrader 5")

    account = mt5.account_info()

    if account:
        print("Account:", account.login)
        print("Broker:", account.server)
        print("Balance:", account.balance)

    return True


def disconnect_mt5():

    mt5.shutdown()
    print("MT5 disconnected")


if __name__ == "__main__":

    if connect_mt5():
        input("Press Enter to disconnect...")
        disconnect_mt5()
