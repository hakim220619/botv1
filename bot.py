import time
import MetaTrader5 as mt5

from core.mt5_connector import connect, get_positions
from core.trade_executor import open_order
from core.risk_management import check_drawdown, close_all
from utils.notifier import send
from utils.news_filter import is_news_time
from config import SYMBOLS, LOT
from ai.predict import predict_signal

# ======================
# INIT
# ======================
connect()
print("✅ BOT STARTED...")

# ======================
# MAIN LOOP
# ======================
while True:
    try:
        # ======================
        # NEWS FILTER
        # ======================
        if is_news_time():
            print("📰 NEWS TIME - STOP TRADING")
            time.sleep(60)
            continue

        # ======================
        # RISK CONTROL (ANTI MC)
        # ======================
        if check_drawdown():
            print("⚠️ MAX DRAWDOWN HIT")
            send("⚠️ MAX DRAWDOWN HIT - CLOSE ALL")
            close_all()
            time.sleep(60)
            continue

        # ======================
        # LOOP SYMBOL
        # ======================
        for symbol in SYMBOLS:
            try:
                # pastikan symbol aktif
                if not mt5.symbol_select(symbol, True):
                    print(f"❌ Symbol {symbol} tidak tersedia")
                    continue

                positions = get_positions(symbol)

                # ambil signal AI
                signal = predict_signal(symbol)

                print(f"{symbol} → SIGNAL: {signal} | POSITIONS: {len(positions)}")

                # ======================
                # ENTRY
                # ======================
                if len(positions) == 0:
                    if signal == "BUY":
                        print(f"🟢 OPEN BUY {symbol}")
                        open_order(symbol, LOT, mt5.ORDER_TYPE_BUY)
                        send(f"🟢 BUY {symbol}")

                    elif signal == "SELL":
                        print(f"🔴 OPEN SELL {symbol}")
                        open_order(symbol, LOT, mt5.ORDER_TYPE_SELL)
                        send(f"🔴 SELL {symbol}")

                    else:
                        print(f"⏸️ HOLD {symbol}")

            except Exception as e:
                print(f"❌ ERROR SYMBOL {symbol}: {e}")

        # ======================
        # DELAY (ANTI SPAM)
        # ======================
        time.sleep(10)

    except Exception as e:
        print(f"🔥 FATAL ERROR: {e}")
        send(f"🔥 BOT ERROR: {e}")
        time.sleep(30)