"""
You are going to be given a non-empty string. Your job is to return the middle character(s) of the string.

If the string's length is odd, return the middle character.
If the string's length is even, return the middle 2 characters.

Examples:
"test" --> "es"
"testing" --> "t"
"middle" --> "dd"
"A" --> "A"
"""

def get_middle(word):
    middle = int(len(word)/2)
    if len(word) % 2 == 0:
        return word[middle-1:middle+1]
    else:
        return word[middle]