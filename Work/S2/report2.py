# report.py
import csv


def read_portfolio(filename):
    """
    Read a stock portfolio file into a list of dictionaries with keys
    name, shares, and price.
    """
    portfolio = []
    with open(filename) as f:
        rows = csv.reader(f)
        headers = next(rows)

        for rowno, row in enumerate(rows):
            holding = dict(zip(headers, row))
            try:
                name = holding['name']
                shares = int(holding['shares'])
                price = float(holding['price'])
                stock = {'name': name, 'shares': shares, 'price': price}
                portfolio.append(stock)
            except ValueError:
                print(f'Row {rowno}: Bad row: {row}')

        # for row in rows:
        #    stock = {'name': row[0], 'shares': int(row[1]), 'price': float(row[2])}
        #    portfolio.append(stock)

    return portfolio


def read_prices(filename):
    """
    Read a CSV file of price data into a dict mapping names to prices.
    """
    prices = {}
    with open(filename) as f:
        rows = csv.reader(f)
        for row in rows:
            try:
                prices[row[0]] = float(row[1])
            except IndexError:
                pass

    return prices


portfolio = read_portfolio('ML/practical-python/Work/Data/portfoliodate.csv')
prices = read_prices('ML/practical-python/Work/Data/prices.csv')

# Calculate the total cost of the portfolio
total_cost = 0.0
for s in portfolio:
    total_cost += s['shares'] * s['price']

print('Total cost', total_cost)

# Compute the current value of the portfolio
total_value = 0.0
for s in portfolio:
    total_value += s['shares'] * prices[s['name']]

print('Current value', total_value)
print('Gain', total_value - total_cost)


def make_report(portfolio, prices):
    stocks = []
    for holding in portfolio:
        stocks.append(
            (
                holding['name'],
                holding['shares'],
                prices[holding['name']],
                prices[holding['name']] - holding['price'],
            )
        )

    return stocks


report = make_report(portfolio, prices)
stock_report = []
for n, s, p, c in report:
    fp = '$' + f'{p:.2f}'
    stock_report.append(f'{n:>10s}{s:>11d}{fp:>11s}{c:>11.2f}')

headers = ('Name', 'Shares', 'Price', 'Change')
formatted_headers = (
    f'{headers[0]:>10s}{headers[1]:>11s}{headers[2]:>11s}{headers[3]:>11s}'
)

line = '---------- ---------- ---------- ----------'

print(formatted_headers)
print(line)

for stock in stock_report:
    print(stock)
