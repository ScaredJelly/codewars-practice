"""
You will be given an array of numbers.

You have to sort the odd numbers in ascending order

while leaving the even numbers at their original positions.

Examples

[7, 1]  =>  [1, 7]
[5, 8, 6, 3, 4]  =>  [3, 8, 6, 5, 4]
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]  =>  [1, 8, 3, 6, 5, 4, 7, 2, 9, 0]
"""

def sort_array(source_array):

    odd_numbers = sorted([number for number in source_array if number % 2 != 0])
    print (odd_numbers)

    odd_int = 0

    for i in range(len(source_array)):
        if source_array[i] % 2 != 0:
            source_array[i] = odd_numbers[odd_int]
            odd_int += 1

    print (source_array)

print(sort_array([1, 4, 9, 2, 5]))

# loop through to find the even numbers
# even_numbers = [number for number in source_array if number % 2 == 0]
#
# # can it remember what position the even number is at?
#
# # print even list
# print(f"Here are the even numbers: {even_numbers}")
#
# # loop through to find all the odd numbers and put into a new temp list?
# odd_numbers = [number for number in source_array if number % 2 != 0]
#
# # new list that inserts the odd numbers in ASC order
# odd_numbers = sorted(odd_numbers)

# but also inputs the even numbers in the original position

# print(f"Here are the odd numbers: {odd_numbers}")