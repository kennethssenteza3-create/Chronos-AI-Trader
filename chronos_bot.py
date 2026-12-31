# ==================================
# CHRONOS AI TRADER V1
# Exness MetaTrader 5 Trading Bot
# ==================================

import time

BOT_NAME = "Chronos AI Trader"
VERSION = "1.0"

# Trading Settings
SYMBOL = "EURUSD"
TIMEFRAME = "M15"

RISK_PERCENT = 1.0
DAILY_LOSS_LIMIT = 3.0

STOP_LOSS_POINTS = 300
TAKE_PROFIT_POINTS = 600

MAGIC_NUMBER = 20261231

# Bot Status
BOT_ACTIVE = False


def start_bot():
    print(BOT_NAME)
    print("Version:", VERSION)
    print("Trading Platform: Exness MT5")
    print("Symbol:", SYMBOL)
    print("Timeframe:", TIMEFRAME)
    print("Risk:", RISK_PERCENT, "%")
    print("Daily Loss Limit:", DAILY_LOSS_LIMIT, "%")
    print("Bot is ready for development.")
    print("No real trades will be placed.")


if __name__ == "__main__":
    start_bot()
