# ==================================
# CHRONOS AI TRADER
# AUTOMATIC LOT CALCULATOR
# ==================================

import MetaTrader5 as mt5


def calculate_lot(symbol, risk_amount, entry_price, stop_loss):

    info = mt5.symbol_info(symbol)

    if info is None:
        print("Symbol not found")
        return 0.0

    tick_size = info.trade_tick_size
    tick_value = info.trade_tick_value

    if tick_size <= 0 or tick_value <= 0:
        print("Invalid tick information")
        return 0.0

    stop_distance = abs(entry_price - stop_loss)

    if stop_distance <= 0:
        print("Invalid Stop Loss")
        return 0.0

    loss_per_lot = (
        stop_distance / tick_size
    ) * tick_value

    if loss_per_lot <= 0:
        return 0.0

    lot = risk_amount / loss_per_lot

    lot_step = info.volume_step
    lot_min = info.volume_min
    lot_max = info.volume_max

    lot = int(lot / lot_step) * lot_step

    lot = min(lot, lot_max)

    if lot < lot_min:
        print("Risk too small for minimum lot")
        return 0.0

    return round(lot, 8)


if __name__ == "__main__":
    print("Chronos Lot Calculator Ready")
