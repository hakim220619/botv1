import pandas as pd

def backtest(df, strategy_func):
    balance = 100
    wins = 0
    losses = 0

    for i in range(len(df)-1):
        signal = strategy_func(df.iloc[:i+1])

        if signal == "BUY":
            if df.iloc[i+1]['close'] > df.iloc[i]['close']:
                wins += 1
                balance += 1
            else:
                losses += 1
                balance -= 1

    winrate = wins / (wins + losses) * 100
    print(f"Balance: {balance}, Winrate: {winrate}%")