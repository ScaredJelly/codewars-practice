"""
Numbers ending with zeros are boring.

They might be fun in your world, but not here.

Get rid of them. Only the ending ones.

1450   -> 145
960000 -> 96
1050   -> 105
-1050  -> -105
0      -> 0
Note: Zero should be left as it is.
"""

def no_boring_zeros(number):
    new_list = list(str(number))

    corrected_list = []

    for i in new_list:
        if i != "0":
            corrected_list.append(i)

    if new_list[-1] == "0":
        corrected_list.remove("0")

    print ("".join(corrected_list))


no_boring_zeros(1050)


