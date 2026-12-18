# bounce.py
#
# Exercise 1.5

height = 100
bounce = 0

for i in range(10):
    bounce += 1
    height *= 0.6
    print(bounce, round(height, 4))
