import time
from datetime import datetime
import yfinance as yf

while True:
    try:
        ticker = yf.Ticker("005930.KS")

        quote = ticker.fast_info

        print(
            f"[{datetime.now():%H:%M:%S}] "
            f"현재가: {quote['lastPrice']:,.0f}원"
        )

        time.sleep(5)

    except KeyboardInterrupt:
        break

    except Exception as e:
        print(e)
        time.sleep(5)