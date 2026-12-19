# python primitives
# integers
# floats
# strings

# None type can be used as a placeholder, evals to false
if not None:
    print('Yes')

# data structures
# 100 shares of GOOG at $490.10
# float, strings, int

# tuples
s = ('GOOG', 100, 490.1)
# () can be omitted
s = 'GOOG', 100, 490.1
# special cases
t = () # 0-tuple, empty
w = ('GOOG') # 1-tuple, 1 item

# tuple contents are ordered like an array
print(s[0], s[1], s[2])

# tuple contents are immutable
# s[1] = 0 will cause an error

# can make a new tuple though
s = (s[0], 75, s[2])

# tuple packing - related items together in a single entity
s = ('GOOG', 100, 490.1)

# tuple unpacking
name, shares, price = s # vars on left need to match tuple structure
print(name, shares, price) 

# tuples vs lists
# tuples are more than read only lists
record = ('GOOG', 100, 490.1) # record in a portfolio - used for a single item with multiple parts
symbols = ['GOOG','AAPL','IBM'] # list representing 3 symbols

#dictionaries
# harsh tables or associative arrays
s = {
    'name': 'GOOG',
    'shares': 100,
    'price': 490.1
}

# to add or modify values assign using the key names
s['shares'] = 75
s['date'] = '6/6/2007'

# to delete, use del
del s['date']

# Dictionaries are useful where there are many different values, increase readability