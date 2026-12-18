a = "yes"
b = "No"
c = """
gorlock
the
destroyer
"""
# no diff between single/double quote, but same must be used for open and close

# escape sequences
a = "\xf1"
b = "\u2200"
c = "\U0001d122"
d = "\N{FOR ALL}"
print(a, b, c, d)

a = "Hello World"
b = a[0]  # H
c = a[4]  # o
d = a[-1]  # d -  end of string

# slicing/selecting:
# starting index is included, ending index is not included. missing assumes start/end
d = a[:5] # Hello
e = a[6:] # world
f = a[3:8] # lo wo
g = a[-5:] # world

# concatentation
a = 'Hello' + ' World' # Hello World
b = 'Say ' + a # Say Hello World

# length (len)
s = 'Hello'
print(len(s)) # 5

# Membership test 'in', 'not in'
t = 'e' in s # True
f = 'x'  in s # False
g = 'hi' not in s # True

# replication
rep = s * 5 # HelloHelloHelloHelloHello

# string methods

#example: .strip
s = ' Hello'
print(s.strip())

# case conversion
s = 'Hello'
l = s.lower()
u = s.upper()
print(l, u)

# replacing text
s = "hello"
t = s.replace('e', 'ekek')
print(t)

# STRINGS ARE IMMUTABLE
# once a string is created it cannot be modified
# All operations and methods that manipulate string data make new strings

# converting to string
x = 42
print(str(x))

# byte strings
data = b'Hello World\r\n'
print(len(data))
print(data[0:5])
print(data.replace(b'Hello', b'Cruel'))

data[0] # returns integer 72, ASCII code for 'H'

text = data.decode('utf-8') # bytes -> text
data = text.encode('utf-8') # text -> bytes
#utf-8 is a type of encoding

# raw strings - lowercase r
rs = r'c:\newdata\test' # backslash uninterpreted
print(rs)

# f strings
name = "IBM"
shares = 100
price = 91.1

a = f'{name:>10s} {shares:10d} {price:10.2f}'
print(a)

b = f'Cost = ${shares*price:0.2f}'
print(b)