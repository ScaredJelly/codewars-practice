"""
In this little assignment you are given a string of space separated numbers,
and have to return the highest and lowest number.

Examples

high_and_low("1 2 3 4 5") # return "5 1"
high_and_low("1 2 -3 4 5") # return "5 -3"
high_and_low("1 9 3 4 -5") # return "9 -5"
Notes

All numbers are valid Int32, no need to validate them.
There will always be at least one number in the input string.
Output string must be two numbers separated by a single space, and highest number is first.
"""
from num2words.lang_IT import exponent_length_to_string


def high_and_low(numbers):
    split_list = numbers.split(" ")

    new_list = []

    for number in split_list:
        turned_into_int = int(number)
        new_list.append(turned_into_int)


    max_number_turn_to_string = str(max(new_list))
    min_number_turn_to_string = str(min(new_list))

    print(max_number_turn_to_string + " " + min_number_turn_to_string)


high_and_low("8 3 -5 42 -1 0 0 -9 4 7 4 -4")