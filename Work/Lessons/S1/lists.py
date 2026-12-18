# brackets to define lists
names = ['Elwood', 'Jake', 'Curtis']
nums = [39, 38, 42, 65, 111]

# lists can hold items of any types
names.append('Murphy')  # adds at middle
names.insert(2, 'Aretha')  # adds at index 2, shifts everything else down

# list concatenation
s = [1, 2, 3]
t = ['a', 'b']
print(s + t)

# lists are zero indexed
names = ['Elwood', 'Jake', 'Curtis']
print(names[0], names[1], names[2])
print(names[-1])  # same as strings, count from end.

# lists can be modified
names[1] = 'Joliet Jake'
print(names)

# length
print(len(names))

# membership
print('Elwood' in names)
print('Britney' not in names)

# replication
s = [1, 2, 3]
print(s * 3)

# list iteration
for name in names:
    # make use of each name
    print(name)

# like for each from java

# list search
names = ['Elwood', 'Jake', 'Curtis']
print(names.index('Curtis'))  # 2
# if element is present more than once, index() will return the index of the first occurence
# if element isn't found, will raise a ValueError exception

# list removal
names.remove('Curtis')
del names[1]
print(names)

# removing an item does not leave a hole, it shifts everything else in front of it to fill.
# remove() only removes the first occurence

# list sorting
s = [10, 1, 7, 3]
s.sort()
print(s)

# reverse
s = [10, 1, 7, 3]
s.sort(reverse=True)
print(s)

# any ordered data
s = ['foo', 'bar', 'spam']
s.sort()
print(s)
# sorted(s) makes a new list
t = sorted(s)

# lists and math - CAUTION: LISTS NOT FOR MATH
nums = [1, 2, 3, 4, 5]
print(nums * 2)

print(nums + [10, 11, 12, 13])  # concatenation, not addition