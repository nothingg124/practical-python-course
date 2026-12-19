import csv
from report import read_portfolio
from pprint import pprint

def read_prices(filename):
    stocks = {}
    with open(filename, 'rt') as f:
        rows = csv.reader(f)
        for row in rows:
            try:
                stocks[row[0]] = float(row[1])
            except IndexError:
                print('index error')

    return stocks

portfolio = read_portfolio(r'ML\practical-python\Work\Data\portfolio.csv')
prices = read_prices(r'ML\practical-python\Work\Data\prices.csv')
value = 0

for holding in portfolio:
    value += prices[holding['name']] * holding['shares']

print('Portfolio value:', value)