"""
Given a random non-negative number, you have to return the digits of this number within an array in reverse order.

Example (Input => Output):

35231 => [1,3,2,5,3]
0     => [0]
"""

def digitize(n):
    new_list = list(map(int, str(n)))
    reversed = new_list[::-1]
    print(reversed)

    # reversed = list(map(int, n))[::-1]
    # print (reversed)


digitize(548702838394)