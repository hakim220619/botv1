import MetaTrader5 as mt5
from config import MAX_DRAWDOWN

def check_drawdown():
    positions = mt5.positions_get()
    if not positions:
        return False

    total = sum(p.profit for p in positions)
    return total <= MAX_DRAWDOWN

def close_all():
    positions = mt5.positions_get()
    for p in positions:
        symbol = p.symbol
        volume = p.volume
        order_type = mt5.ORDER_TYPE_SELL if p.type == 0 else mt5.ORDER_TYPE_BUY

        price = mt5.symbol_info_tick(symbol).bid if order_type == mt5.ORDER_TYPE_SELL else mt5.symbol_info_tick(symbol).ask

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": volume,
            "type": order_type,
            "position": p.ticket,
            "price": price,
            "deviation": 10,
        }

        mt5.order_send(request)