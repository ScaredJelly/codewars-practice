"""
Complete the function that takes two integers (a, b, where a < b)
and return an array of all integers between the input parameters, including them.

For example:

a = 1
b = 4
--> [1, 2, 3, 4]
"""

def between(a,b):
    # set the ranges
    r1 = a
    r2 = b + 1

    new_list = list(range(r1,r2))

    print (new_list)

# kata solution:
# return list(range(a,b+1))

print(between(-2, 2))