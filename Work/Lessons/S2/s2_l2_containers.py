# programs work with many objects
# lists - ordered data
# dictionaries - unordered data
# sets - unordered collection of unique items

# use lists when order matters
# e.g list of tuples

portfolio = [
    ('GOOG', 100, 490.1),
    ('IBM', 50, 91.3),
    ('CAT', 150, 83.44),
]
print(portfolio[0], portfolio[2])

# list construction
# building a list from scratch
records = []  # empty

records.append(('GOOG', 100, 490.1))
records.append(('IBM', 50, 91.3))

with open('ML/practical-python/work/data/portfolio.csv', 'rt') as f:
    next(f)
    for line in f:
        row = line.split(',')
        records.append((row[0], int(row[1]), float(row[2])))

# dicts as a container
# fast for lookups by key name
prices = {'GOOG': 513.25, 'CAT': 87.22, 'IBM': 93.37, 'MSFT': 44.12}
print(prices['IBM'], prices['GOOG'])

# dict construction
prices = {}

prices['GOOG'] = 513.25
prices['CAT'] = 87.22
prices['IBM'] = 93.37

# using file to build
prices = {}

with open('ML/practical-python/work/data/portfolio.csv', 'rt') as f:
    next(f)
    for line in f:
        row = line.split(',')
        prices[row[0]] = float(row[2])

print(prices)

# testing key existence
d = {'key': 0}
key = 'key'
if key in d:
    print('Yes')

# can use .get to look up a value that might not exist and provide default if it doesnt
print(prices.get('IBM', 0.0))
# composite keys
# almost any type can be used as a dictionary key in Python
# key must be of a type that is immutable, eg tuples

holidays = {(1, 1): "New Year's", (3, 14): 'Pi Day', (9, 13): "Programmer's Day"}

print(holidays[(3, 14)])
# key type has to be mutable

# set - unordered unique items
tech_stocks = { 'IBM', 'AAPL', 'MSFT'}
# alt syntax
tech_stocks = set(['IBM', 'AAPL', 'MSFT'])

# sets useful for membership test
print('IBM' in tech_stocks)
print('FB' in tech_stocks)

# sets useful for duplicate elimination
names = ['IBM', 'AAPL', 'GOOG', 'IBM', 'GOOG', 'YHOO']
unique = set(names)
print(unique)

# additional set operations
unique.add('CAT') # add
unique.remove('YHOO') # remove

# s1 | s2 = set union
# s1 & s2 = set intersection
# s1 - s2 = set difference

