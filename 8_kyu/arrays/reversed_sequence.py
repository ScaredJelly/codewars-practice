"""
Build a function that returns an array of integers from n to 1 where n>0.

Example : n=5 --> [5,4,3,2,1]
"""

def reverse_seq(n):
    new_list = []

    for i in range(1,n+1):
        new_list.append(i)

    new_list.reverse()
    print(new_list)





reverse_seq(5)