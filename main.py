import numpy as np
peak = 0
max_drawdown = 0
import yfinance as yf

data = yf.download("AAPL", period="1y", interval="1d")
prices = data["Close"].squeeze().dropna().tolist()
prices = [float(p) for p in prices]

starting_cash = 1000
cash = starting_cash
shares = 0
trades = 0
wins = 0
losses = 0
buy_price = 0

equity_curve = []

for i in range(3, len(prices)):

    price = prices[i]

    moving_average = (
        prices[i-1] +
        prices[i-2] +
        prices[i-3]
    ) / 3

    if shares == 0 and price > moving_average:
        shares = 1
        cash -= price
        trades += 1
        buy_price = price
        print("BUY at", price)

    elif shares == 1 and price < moving_average:
        shares = 0
        cash += price
        trades += 1

        if price > buy_price:
            wins += 1
        else:
            losses += 1

        print("SELL at", price)

    equity = cash + (shares * price)
    equity_curve.append(equity)
    if equity > peak:
     peak = equity

    drawdown = (peak - equity) / peak * 100
    if drawdown > max_drawdown:
     max_drawdown = drawdown

last_price = prices[-1]

portfolio_value = cash + (shares * last_price)
buy_hold_value = starting_cash * (last_price / prices[0])

buy_hold_return = ((buy_hold_value - starting_cash)/ starting_cash) * 100
profit = portfolio_value - starting_cash
return_pct = (profit / starting_cash) * 100
daily_returns = []

for i in range(1, len(equity_curve)):
    r = (
        equity_curve[i] - equity_curve[i-1]
    ) / equity_curve[i-1]

    daily_returns.append(r)

if len(daily_returns) > 1:
    sharpe_ratio = (
        np.mean(daily_returns)
        / np.std(daily_returns)
    ) * (252 ** 0.5)
else:
    sharpe_ratio = 0

if wins + losses > 0:
    win_rate = (wins / (wins + losses)) * 100
else:
    win_rate = 0

if trades > 0:
    average_profit = profit / trades
else:
    average_profit = 0

print("\n---RESULTS---")
print("cash:", cash)
print("shares:", shares)
print("last price:", last_price)
print("portfolio value:", portfolio_value)
print("profit:", profit)
print("return%:", return_pct)
print("trades:", trades)
print("wins:", wins)
print("losses:", losses)
print("win rate:", win_rate)
print("average profit per trade", average_profit)
print("max drawdown:", max_drawdown)
print("Sharpe Ratio:", sharpe_ratio)
print("Buy & Hold Value:", buy_hold_value)
print("Buy & Hold Return%:", buy_hold_return)
print("\nEquity Curve:", equity_curve)
# all imports
# yfinance download
# strategy loop
# results printing

# ADD GRAPH HERE (LAST LINE)
import matplotlib.pyplot as plt

plt.plot(equity_curve)
plt.title("Equity Curve - Trading Strategy")
plt.xlabel("Time")
plt.ylabel("Portfolio Value")
##plt.show()