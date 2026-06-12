"""
A pangram is a sentence that contains every single letter of the alphabet at least once.

For example, the sentence "The quick brown fox jumps over the lazy dog" is a pangram,
because it uses the letters A-Z at least once (case is irrelevant).

Given a string, detect whether or not it is a pangram.

Return True if it is,

False if not.

Ignore numbers and punctuation.
"""
def is_pangram(sentence):
    missing = ""

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    lower_case = sentence.lower()

    for letter in alphabet:
        if letter not in lower_case:
            missing = missing+letter


    print (missing)
    if (len(missing) != 0):
        return False
    else:
        return True


print(is_pangram("Cwm fjord bank glyphs vext quiz"))

# alternative:
# import string
#
# def is_pangram(s):
#     s = s.lower()
#     for char in 'abcdefghijklmnopqrstuvwxyz':
#         if char not in s:
#             return False
#     return True