prices=[100,102,101,105,107,103,110,108,104,106]
starting_cash=1000
cash=starting_cash
shares=0
trades=0
wins=0
losses=0
buy_price=0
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
last_price = prices[-1]

portfolio_value = cash + (shares * last_price)
profit = portfolio_value - starting_cash
return_pct = (profit / starting_cash) * 100
if wins + losses > 0:
    win_rate = (wins / (wins + losses)) * 100
else:
    win_rate = 0
if trades > 0:
    average_profit = profit / trades
else:
    average_profit = 0


print("\n---RESULTS---")
print("cash:",cash)
print("shares:",shares)
print("last price:",last_price)
print("portfolio value:",portfolio_value)
print("profit:",profit)
print("return%:",return_pct)
print("trades:",trades)
print("wins:",wins)
print("losses:",losses)
print("win rate:",win_rate)
print("average profit per trade",average_profit)
print("Price:", price, "MA:", moving_average)