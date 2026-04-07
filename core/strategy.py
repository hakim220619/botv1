import joblib

model = joblib.load("ai/model.pkl")

def get_signal(df):
    last = df.iloc[-1]
    X = [[last['ema20'], last['ema50'], last['rsi']]]
    pred = model.predict(X)[0]
    return "BUY" if pred == 1 else "SELL"