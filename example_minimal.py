#!/usr/bin/env python3
"""
🎯 HYPERION3 - MINIMAL FUNCTIONAL EXAMPLE
Tutorial: Your first bot in 5 minutes (no APIs, data included)
"""

import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def create_sample_data():
    """Create sample data for testing"""
    print("📊 Creating sample data...")

    # Generate 1000 simulated BTC data points
    np.random.seed(42)  # For reproducibility
    dates = pd.date_range(start='2024-01-01', periods=1000, freq='1H')

    # Simulate BTC price with trend and volatility
    price = 50000  # Initial price
    returns = np.random.normal(0.0001, 0.02, 1000)  # Returns with positive drift
    prices = []

    for i, ret in enumerate(returns):
        price = price * (1 + ret)
        prices.append(price)

    # Create OHLCV data
    df = pd.DataFrame({
        'timestamp': dates,
        'open': prices,
        'high': [p * (1 + np.random.uniform(0, 0.01)) for p in prices],
        'low': [p * (1 - np.random.uniform(0, 0.01)) for p in prices],
        'close': prices,
        'volume': np.random.uniform(1000000, 5000000, 1000)
    })

    # Ensure high >= low >= close and open
    for i in range(len(df)):
        high = max(df.iloc[i]['open'], df.iloc[i]['close'])
        low = min(df.iloc[i]['open'], df.iloc[i]['close'])
        df.at[i, 'high'] = max(df.iloc[i]['high'], high)
        df.at[i, 'low'] = min(df.iloc[i]['low'], low)

    return df

def simple_strategy(df):
    """Simple strategy: buy when RSI < 30, sell when RSI > 70"""
    print("🧠 Computing technical indicators...")

    # Compute simple RSI
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))

    # Compute SMA
    sma_20 = df['close'].rolling(window=20).mean()

    # Generate signals
    signals = []
    position = 0  # 0 = no position, 1 = long, -1 = short

    for i in range(len(df)):
        if i < 20:  # Wait for enough data
            signals.append(0)
            continue

        current_rsi = rsi.iloc[i]
        current_price = df.iloc[i]['close']
        current_sma = sma_20.iloc[i]

        # Simple trading logic
        if current_rsi < 30 and current_price > current_sma and position != 1:
            signals.append(1)  # Buy signal
            position = 1
        elif current_rsi > 70 and position == 1:
            signals.append(-1)  # Sell signal
            position = 0
        else:
            signals.append(0)  # No signal

    return signals, rsi

def backtest_simple(df, signals):
    """Simple backtest of the strategy"""
    print("🧪 Running backtest...")

    initial_balance = 10000
    balance = initial_balance
    position = 0
    trades = []
    equity_curve = [initial_balance]

    for i, signal in enumerate(signals):
        current_price = df.iloc[i]['close']

        if signal == 1 and position == 0:  # Buy
            position = balance / current_price
            balance = 0
            trades.append(f"BUY: {position:.4f} BTC at ${current_price:.2f}")

        elif signal == -1 and position > 0:  # Sell
            balance = position * current_price
            trades.append(f"SELL: {position:.4f} BTC at ${current_price:.2f} - Profit: ${balance - initial_balance:.2f}")
            position = 0

        # Compute current equity
        current_equity = balance if position == 0 else position * current_price
        equity_curve.append(current_equity)

    # Close final position if necessary
    if position > 0:
        final_price = df.iloc[-1]['close']
        balance = position * final_price
        trades.append(f"FINAL CLOSE: {position:.4f} BTC at ${final_price:.2f}")

    return balance, trades, equity_curve

def analyze_results(initial_balance, final_balance, trades, equity_curve):
    """Analyze backtest results"""
    print("\n" + "="*50)
    print("📊 BACKTEST RESULTS")
    print("="*50)

    total_return = (final_balance - initial_balance) / initial_balance * 100

    print(f"💰 Initial balance: ${initial_balance:,.2f}")
    print(f"💰 Final balance: ${final_balance:,.2f}")
    print(f"📈 Total return: {total_return:.2f}%")
    print(f"🔄 Number of trades: {len([t for t in trades if 'SELL' in t])}")

    # Compute max drawdown
    peak = initial_balance
    max_dd = 0
    for equity in equity_curve:
        if equity > peak:
            peak = equity
        drawdown = (peak - equity) / peak * 100
        if drawdown > max_dd:
            max_dd = drawdown

    print(f"📉 Max Drawdown: {max_dd:.2f}%")

    print("\n🔄 Trade history:")
    for trade in trades[:5]:  # Show first 5
        print(f"  {trade}")
    if len(trades) > 5:
        print(f"  ... and {len(trades) - 5} more trades")

def main():
    """Main example"""
    print("🚀 HYPERION3 - MINIMAL EXAMPLE")
    print("=" * 40)
    print("🎯 This example does NOT require APIs or complex configuration")
    print("📊 Uses simulated data and a simple strategy")
    print("⚠️  Demonstration only - DO NOT use with real money")
    print()

    try:
        # 1. Create sample data
        df = create_sample_data()

        # 2. Apply simple strategy
        signals, rsi = simple_strategy(df)

        # 3. Run backtest
        final_balance, trades, equity_curve = backtest_simple(df, signals)

        # 4. Analyze results
        analyze_results(10000, final_balance, trades, equity_curve)

        print("\n✅ Example completed successfully!")
        print("🎓 Next steps:")
        print("   1. Explore advanced configuration with: python main.py")
        print("   2. Read the documentation in docs/")
        print("   3. Experiment with real data (with EXTREME caution)")

    except Exception as e:
        print(f"❌ Error in example: {e}")
        print("🔧 Verify numpy and pandas are installed:")
        print("   pip install numpy pandas")

if __name__ == "__main__":
    main()
