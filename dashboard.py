# ==================================
# CHRONOS AI TRADER
# TRADING DASHBOARD
# ==================================

import MetaTrader5 as mt5


def show_dashboard():

    print("\n==============================")
    print("      CHRONOS AI TRADER")
    print("==============================")

    account = mt5.account_info()

    if account is None:
        print("MT5: DISCONNECTED")
        return

    print("MT5: CONNECTED")
    print("Account:", account.login)
    print("Broker:", account.server)
    print("Balance:", account.balance)
    print("Equity:", account.equity)
    print("Profit:", account.profit)

    print("==============================")


if __name__ == "__main__":

    if mt5.initialize():

        show_dashboard()

        mt5.shutdown()

    else:

        print("MT5 connection failed")
