# ==================================
# CHRONOS AI TRADER
# RISK MANAGEMENT MODULE
# ==================================

RISK_SETTINGS = {
    "EURUSD": 0.5,
    "XAUUSD": 0.25,
    "BTCUSD": 0.25
}

DAILY_LOSS_LIMIT = 2.0
MAX_OPEN_TRADES = 3


def get_risk_percent(symbol):

    return RISK_SETTINGS.get(symbol, 0.25)


def calculate_risk_amount(balance, symbol):

    risk_percent = get_risk_percent(symbol)

    risk_amount = balance * risk_percent / 100

    return risk_amount


def check_daily_loss(daily_loss, balance):

    if balance <= 0:
        return False

    loss_percent = (daily_loss / balance) * 100

    if loss_percent >= DAILY_LOSS_LIMIT:
        print("DAILY LOSS LIMIT REACHED")
        return False

    return True


def can_open_trade(open_trades):

    if open_trades >= MAX_OPEN_TRADES:
        print("Maximum open trades reached")
        return False

    return True


if __name__ == "__main__":

    balance = 100

    for symbol in RISK_SETTINGS:

        risk = calculate_risk_amount(
            balance, symbol
        )

        print(symbol, "Risk amount:", risk)
