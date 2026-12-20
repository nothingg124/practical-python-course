# 2.7 Objects

# Assignment
# a = value
# s[n] = value
# s.append(value)
# d['key'] = value
# assignments never make a copy of the value being assigned. All assignments are merely reference copies

# Assignment Example
# a = [1,2,3]
# b = a
# c = [a,b]
# only one list, four different references to it
# means that modifying the list affects all references

# Reassignment
# never overwrites the memory used by the previous value
# a = [1,2,3]
# b = a
# a = [4,5,6]
# print a = 4 5 6
# print b = 1 2 3
# variables are names not memory locations

# Identity
# use is operator
# a = 1 2 3
# b = a
# a is b = True
# object identity is an integer, can be obtained using id()
# just use == instead

# shallow copies
# list() and dict() are methods for copying
# new list but list items shared <- shallow copy

# deep copies
# import copy
# copies the object and all objects contained within it

# names, values, types
# variable names do not have a type, only a name, but values have a type
# use type() function

# type checking
# use isInstance(object, type)
# to check, set the type arg to a tuple of types
# too much type checking is excessive

# everything is an object
# numbers, strings, lists, functions, exceptions, classes, instances, etc
# no special kinds of objects, all objects are "first class"
items = [abs, ValueError]
print(items[0](45))
# dont usually do this

