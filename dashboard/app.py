from flask import Flask
import MetaTrader5 as mt5

app = Flask(__name__)

@app.route("/")
def home():
    positions = mt5.positions_get()
    profit = sum(p.profit for p in positions) if positions else 0

    return f"""
    <h1>BOT DASHBOARD</h1>
    <p>Positions: {len(positions) if positions else 0}</p>
    <p>Profit: {profit}</p>
    """

app.run(host="0.0.0.0", port=5000)