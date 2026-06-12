"""
Create a function that always returns True/true for every item in a given list.
However, if an element is the word 'flick',
switch to always returning the opposite boolean value.

Examples

['codewars', 'flick', 'code', 'wars'] ➞ [True, False, False, False]

['flick', 'chocolate', 'adventure', 'sunshine'] ➞ [False, False, False, False]

['bicycle', 'jarmony', 'flick', 'sheep', 'flick'] ➞ [True, True, False, False, True]
Notes

"flick" will always be given in lowercase.
A list may contain multiple flicks.
Switch the boolean value on the same element as the flick itself.
"""


def flick_switch(lst):
    current_value = True
    # the current boolean state - starts as True before we've seen any 'flick'

    new_list = []
    # holds boolean results

    for word in lst:
        if word == 'flick':
            # flip current_value to its opposite (different to hard-coding it!!)
            current_value = not current_value
            new_list.append(current_value)

        else:
            # append current_value as-is
            new_list.append(current_value)

    return new_list  # return list


print(flick_switch(['flick', 'chocolate', 'adventure', 'sunshine']))