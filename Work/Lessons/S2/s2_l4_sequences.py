# python has 3 sequence datatypes: string, list, tuple
# all sequences are ordered, indexed, and have a length

a = 'Hello'
b = [1, 4, 5]
c = ('GOOG', 100, 490.1)

# indexed order
print(a[0], b[-1], c[1])

# lengths
print(len(a), len(b), len(c))

# replication = s * n
print(a*3, b*3, c*3)

# same type concatenation = s + t
print(a+a, b+b, c+c)
# print(a+b) gives an error

# slicing
# subsequence
# syntax - s[start:end]
# start is included, end is exclusive (both must be ints)
a = [0,1,2,3,4,5,6,7,8]

# empty means beginning/end
# negative goes from end (1 INDEXED)
print(a[2:5]) # 2, 3, 4
print(a[-5:]) # 4, 5, 6, 7, 8 <- negative indices are 1 indexed
print(a[:3]) # 0, 1, 2

# reassignment
# slices can be reassigned and deleted
a = [0,1,2,3,4,5,6,7,8,]
a[2:4] = [10, 11, 12] # 0,1,10,11,12,4,5,6,7,8 <- 2 3 replaced with 10 11 12

# deletion
del a [2:4] # 0,1,4,5,6,7,8

# sequence reductions
s = [1, 2, 3, 4]
print(sum(s)) # 10
print(min(s)) # 1
print(max(s)) # 4

# alphabetical order?
t = ['Hello', 'World']
print(max(t))

# iterate over a sequence
# use a for loop
s = [1, 4, 9, 16]

for i in s:
    print(i)

# in each iteration, each item of the sequence placed in iteration variable
# in this case, iterating over sequence s storing items in var i
# variable retains last value once loop finishes

# break statement exits a loop
# leave loops early
# only the innermost loop
i = 3
for z in range(4):
    if z == i:
        print('breaking')
        break
    else:
        print(z)

# continue statement
# skips an element and moves to the next one

# example skipping blank lines
# for line in lines:
#    if line == '\n':
#       continue

# useful when current item is not of interest or needs to be ignored

# looping over integers
for i in range(100):
    pass
    # i = 0, 1, 2, ..., 99

for j in range(10, 20):
    pass
    # j = 10, 11, ..., 20

for k in range(10,50,2):
    pass
    # k = 10, 12, ..., 48 <- steps of 2

# enumerate() function
names = ['Elwood', 'Jake', 'Curtis']
for i, name in enumerate(names):
    # Loops with i = 0, name = 'Elwood'
    # basically adds an extra counter
    pass

# general enum form: 
# enumerate(sequence, start=0)
# enum is good to keep track of count or numbers, faster and less typing

# for and tuples
# if iterating over tuples, can unpack with iteration. 
# # unpacking vars must match
# example: for x, y in tuples:

# zip() combines multiple sequences
columns = ['name', 'shares', 'price']
values = ['GOOG', 100, 490.1]
pairs = zip(columns, values)
# to access result, you need to iterate
for column, value in pairs:
    print(column, value)
# zip is used to create key value pairs for dicts
d = dict(zip(columns, values))

# zip can be used for more tha pairs, but it stops whens the shortest input sequences stops