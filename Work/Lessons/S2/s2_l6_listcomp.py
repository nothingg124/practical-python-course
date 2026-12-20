# creating new lists
a = [1,2,3,4,5]
b = [2*x for x in a] # new list made from items in this sequence
print(b)

# the syntax is:
# [<expression> for <variable_name> in <sequence> ]

# filtering
# [<expression> for <variable_name> in <sequence> if <condition>]

# result = []
# for variable_name in sequence:
#   if condition:
#       result.append(extension)

# digression
# a = [x * x for x in s if x > 0] <- python
# a = {x^2 | x e s, x > 0} <- math set building

