'''
Given an array of numbers, check if any of the numbers are the character codes
for lower case vowels (a, e, i, o, u).

If they are, change the array value to a string of that vowel.

input [100,100,116,105,117,121]=>[100,100,116,"i","u",121] output Return the resulting array.
'''


# my_list = [118,117,120,121,117,98,122,97,120,106,104,116,113,114,113,120,106]
# my_list = list(map(lambda x:
#     "a" if x == 97 else
#     "e" if x == 101 else
#     "i" if x == 105 else
#     "o" if x == 111 else
#     "u" if x == 117 else
#     x, my_list))
#
# print (my_list)

def is_vow(arr):
    arr = list(map(lambda x:
        "a" if x == 97 else
        "e" if x == 101 else
        "i" if x == 105 else
        "o" if x == 111 else
        "u" if x == 117 else
        x, arr))

    return (arr)


# Cleaner solution:



