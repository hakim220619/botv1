import MetaTrader5 as mt5
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import joblib

mt5.initialize()

rates = mt5.copy_rates_from_pos("XAUUSD", mt5.TIMEFRAME_M5, 0, 3000)
df = pd.DataFrame(rates)

data = df[['close']].values

scaler = MinMaxScaler()
data_scaled = scaler.fit_transform(data)

# sequence
X, y = [], []
window = 20

for i in range(window, len(data_scaled)-1):
    X.append(data_scaled[i-window:i])
    y.append(1 if data_scaled[i+1] > data_scaled[i] else 0)

X, y = np.array(X), np.array(y)

model = Sequential()
model.add(LSTM(64, return_sequences=True, input_shape=(window, 1)))
model.add(LSTM(64))
model.add(Dense(1, activation='sigmoid'))

model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
model.fit(X, y, epochs=5, batch_size=32)

model.save("ai/lstm_model.h5")
joblib.dump(scaler, "ai/scaler.pkl")