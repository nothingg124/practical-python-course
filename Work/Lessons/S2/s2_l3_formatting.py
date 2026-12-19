# String Formatting
name = 'IBM'
shares = 100
price = 91.1

# {expression:format} replaced
print(f'{name:>10s} {shares:>10d} {price:>10.2f}')

# Format Codes
# d - decimal integer
# b - binary integer
# x - hexadecimal integer
# f - float 
# e - some other float
# g - float but selective use of E notation
# s - string
# c - character

# Precision, field width
# :>10d integer right aligned in 10 char field
# :<10d integer left aligned in 10 char field
# :<10d integer centered in 10 char field
# :0.2f float with 2 digit precision

# Dictionaries
# format_map applies string formatting to a dictionary of values
# same codes as f string but uses values from dictionary as input

# format() method
# format() applies formatting to args or kwargs
print('{name:>10s} {shares:10d} {price:<10.2f}'.format(name='IBM', shares=100, price=91.1))

print('{:>10s} {:10d} {:10.2f}'.format('IBM', 100, 91.1))

# C-Style Formatting
# formatting operator %



