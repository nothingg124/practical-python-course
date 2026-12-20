# collections module
from collections import *

# counter
portfolio = {
    ('GOOG', 100, 490.1),
    ('GOOG', 50, 91.1) 
}

total_shares = Counter()
for name, shares, price in portfolio:
    total_shares[name] += shares

print(total_shares['GOOG']) # 150

# one many mappings
holdings = defaultdict(portfolio)
for name, shares, price in portfolio:
    holdings[name].append((shares, price))
print(holdings['GOOG']) # list of tuples

# keeping history of the last N things
#history = deque(maxlen=N)
#with open(filename) as f:
#    for line in f:
#        history.append(line)