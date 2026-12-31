# ==================================
# CHRONOS AI TRADER
# CENTRAL CONFIGURATION
# ==================================

BOT_NAME = "Chronos AI Trader"
VERSION = "1.0"

# Trading mode
DEMO_ONLY = True
AUTO_TRADE = False

# Markets
SYMBOLS = [
    "EURUSD",
    "XAUUSD",
    "BTCUSD"
]

# Strategy
TIMEFRAME = "M15"
EMA_FAST = 50
EMA_SLOW = 200
RSI_PERIOD = 14

# Risk settings (% per trade)
RISK_SETTINGS = {
    "EURUSD": 0.5,
    "XAUUSD": 0.25,
    "BTCUSD": 0.25
}

# Protection
DAILY_LOSS_LIMIT = 2.0
MAX_OPEN_TRADES = 3
MAX_TRADES_PER_SYMBOL = 1

# Stop Loss / Take Profit
STOP_LOSS_POINTS = 300
TAKE_PROFIT_POINTS = 600

# Bot operation
SCAN_INTERVAL_SECONDS = 60

print("Chronos AI Trader Configuration Loaded")
