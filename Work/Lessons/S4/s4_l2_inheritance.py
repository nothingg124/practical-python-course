# 4.2 Inheritance

# inheritance used to specialize existing objects

class Parent:
    pass

class Child(Parent):
    pass

# extending: with inheritance, you take an existing class and:
# add new methods
# redefine/override existing methods
# add new attributes
# extending existing code

# other methods are unaffected

# overriding
# class extends an existing method but wants to use
# original implementation
# use super().method to call the previous version

# need to ise __init__ to initalize the parent
# super().__init__()

# inheritance establishes an "is a" relationship
# class Circle(Shape)
# a circle is a shape

# use isinstance(variable, Class)
# checks if the class type of the variable is a Class

# Any code that works with the parent should work with the child

# object base class
# Object parent of all objects in python
# dont have to include that but you can

# Multiple inheritance
# class Child(Mother, Father)
# inherits from both mother and father
# weird details

#