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


def print_report(report):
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


def portfolio_report(file1, file2):
    portfolio = read_portfolio(file1)
    prices = read_prices(file2)
    report = make_report(portfolio, prices)
    print_report(report)


portfolio_report(
    'ML/practical-python-course/Work/Data/portfoliodate.csv',
    'ML/practical-python-course/Work/Data/prices.csv',
)
