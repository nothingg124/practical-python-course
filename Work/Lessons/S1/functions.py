def sumcount(n):
    # sum of first n integers
    total = 0
    while n > 0:
        total += n
        n -= 1
    return total  # return


a = sumcount(100)
print(a)

# libraries

#math
import math

x = math.sqrt(10)
print(x)

# urllib
import urllib.request

u = urllib.request.urlopen('http://www.python.org')
data = u.read()

# errors, exception and handling
file = open('ML/practical-python/Work/Data/portfolio.csv', 'rt')
for line in file:
    fields = line.split(',')
    try:
        shares = int(fields[1])
    except ValueError: # value error must match what you are trying to catch
        print("couldn't parse", line)

# raising exceptions
raise RuntimeError("Gorlock is Big")