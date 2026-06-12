"""
Complete the solution so that it reverses all of the words within the string passed in.

Words are separated by exactly one space and there are no leading or trailing spaces.

Example(Input --> Output):

"The greatest victory is that which requires no battle"
--> "battle no requires which that is victory greatest The"
"""


def reverse_words(s):
    # splits it at every space and puts it into a LIST
    words = s.split(" ")

    # index into the words
    # python way of reversing a list - [::-1]
    reverse_words = words[::-1]

    # join them back up with an empty space
    return " ".join(reverse_words)

reverse_words("hello world!")