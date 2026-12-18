a = True
b = False

c = 4 + True  # 5
d = False

if d == 0:
    print("d is False")


a = 37
b = -299392993727716627377128481812241231
c = 0x7FA8  # hexadecimal
d = 0o253  # octal
e = 0b10001111  # binary

a = 37.45
b = 4e5  # 4 x 10**5, 400,000
c = -1.345e-10

# floats (floating point), are decimals
# 17 digits of precision, exponent from -308 to 308

# FLOATING POINT NUMBERS ARE INEXACT WHEN REPRESENTING DECIMALS
a = 2.1 + 4.2
if a == 6.3:
    print("True")
print(a)

# converting types
x = 1
a = int(x)
b = float(x)

a = 3.14159
print(int(a))

b = '3.14159'
print(float(b))

