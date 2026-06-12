"""
The main idea is to count all the occurring characters in a string.

If you have a string like aba, then the result should be {'a': 2, 'b': 1}.

What if the string is empty? Then the result should be empty object literal, {}.
"""


def count(string):
    # Create an empty dictionary to store each character and its count
    alphabet_dict = {}

    for char in string:
        # If the character isn't in the dictionary yet, add it with a count of 0
        if char not in alphabet_dict:
            alphabet_dict[char] = 0

        # If the character is already in the dictionary, increment its count by 1
        if char in alphabet_dict:
            alphabet_dict[char] = alphabet_dict[char] + 1

    # Return the completed dictionary of character counts
    # Note: if the string was empty, the loop never ran and we just return {}
    return alphabet_dict


print(count('abbabshshjdjj'))