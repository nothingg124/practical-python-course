# pcost.py
#
# Exercise 1.27
import csv
import sys


def portfolio_cost(filename):
    f = open(filename)
    rows = csv.reader(f)
    headers = next(rows)
    total_cost = 0

    for rowno, row in enumerate(rows, start=1):
        record = dict(zip(headers, row))
        try:
            nshares = int(record['shares'])
            price = float(record['price'])
            total_cost += nshares * price
        except ValueError: # catches int and float errors from above
            print(f'Row {rowno}: Bad row: {row}')
    f.close()

    return total_cost;

filename = 'ml/practical-python/work/data/portfoliodate.csv'

cost = portfolio_cost(filename)
print('Total cost:', cost)
