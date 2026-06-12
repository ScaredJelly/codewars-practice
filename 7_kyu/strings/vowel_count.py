"""
Return the number (count) of vowels in the given string.

We will consider a, e, i, o, u as vowels for this Kata (but not y).

The input string will only consist of lower case letters and/or spaces.
"""


def get_count(sentence):
    vowels = ["a", "e", "i", "o", "u"]
    sentence_list = list(sentence)

    print("turns sentence into a list")
    print(sentence_list)

    vowel_list = []

    for letter in sentence_list:
        if letter in vowels:
            vowel_list.append(letter)

    print (vowel_list)
    print (len(vowel_list))

get_count("abracadabra")

# alternative solution:
# num_vowels = 0
# for i in inputStr:
#     vowels = 'aeiouAEIOU'
#     if i in vowels:
#         num_vowels += 1
# return num_vowels

# alternative solution 2:
# return sum(c in 'aeiouAEIOU' for c in s)