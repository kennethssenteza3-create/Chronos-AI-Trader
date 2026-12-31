# ==================================
# CHRONOS AI TRADER
# TRADE LOGGER
# ==================================

import csv
import os
from datetime import datetime

LOG_FILE = "chronos_trades.csv"


def log_event(symbol, event, details):

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "Date",
                "Time",
                "Symbol",
                "Event",
                "Details"
            ])

        now = datetime.now()

        writer.writerow([
            now.date(),
            now.time(),
            symbol,
            event,
            details
        ])

    print("Event recorded:", symbol, event)


if __name__ == "__main__":

    log_event(
        "EURUSD",
        "SIGNAL",
        "BUY signal generated"
    )

    print("Chronos Logger Ready")
