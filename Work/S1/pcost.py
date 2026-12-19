# pcost.py
#
# Exercise 1.27
import csv
import sys

def portfolio_cost(filename):
    f = open(filename)
    # next(f)
    total = 0

     #for line in f:
        #row = line.split(',')
        #try:
         #   total += int(row[1]) * float(row[2])
        #except ValueError:
         #   print('could not parse line', line)
        # print(row)

    rows = csv.reader(f)
    next(rows)
    for row in rows:
        total += int(row[1]) * float(row[2])

    print('Total cost is', total)
    f.close()

if len(sys.argv) == 2:
    filename = sys.argv[1]
else:
    filename = 'ml/practical-python/work/data/portfolio.csv'

cost = portfolio_cost(filename)
print('Total cost:', cost)
