import pandas as pd

def analyze_candles(candles):
    signals = []
    for i in range(1, len(candles)):
        prev = candles.iloc[i-1]
        curr = candles.iloc[i]
        if prev['close'] < prev['open'] and curr['close'] > curr['open'] and curr['close'] > prev['open'] and curr['open'] < prev['close']:
            signals.append("BUY")
        elif prev['close'] > prev['open'] and curr['close'] < curr['open'] and curr['open'] > prev['close'] and curr['close'] < prev['open']:
            signals.append("SELL")
        else:
            signals.append(None)
    signals.insert(0, None)
    return signals