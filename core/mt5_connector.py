import MetaTrader5 as mt5

def connect():
    if not mt5.initialize():
        print("MT5 gagal connect")
        quit()

def get_positions(symbol=None):
    return mt5.positions_get(symbol=symbol) or []