import numpy as np
import MetaTrader5 as mt5
import pandas as pd
import joblib
from tensorflow.keras.models import load_model

model = load_model("ai/lstm_model.h5")
scaler = joblib.load("ai/scaler.pkl")

def predict_signal(symbol):
    rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M5, 0, 50)
    df = pd.DataFrame(rates)

    data = df[['close']].values
    data_scaled = scaler.transform(data)

    seq = data_scaled[-20:]
    seq = np.reshape(seq, (1, 20, 1))

    prob = model.predict(seq)[0][0]

    # 🔥 CONFIDENCE FILTER DI SINI
    if prob > 0.7:
        return "BUY"
    elif prob < 0.3:
        return "SELL"
    else:
        return "HOLD"