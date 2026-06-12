"""
Given a set of numbers, return the additive inverse of each.

Each positive becomes negatives, and the negatives become positives.

[1, 2, 3, 4, 5] --> [-1, -2, -3, -4, -5]
[1, -2, 3, -4, 5] --> [-1, 2, -3, 4, -5]
[] --> []
"""

def invert(lst):

    new_list = []

    for number in lst:
        if number > 0:
            new_list.append(-abs(number))
        else:
            new_list.append(abs(number))
    print (new_list)

print (invert([1,-2,3,-4,5]))


# alternative:
# return [-x for x in lst]