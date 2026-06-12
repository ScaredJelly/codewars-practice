"""
Simple, given a string of words, return the length of the shortest word(s).

String will never be empty and you do not need to account for different data types.
"""

def find_short(sentence):
    # split sentence into words
    words = sentence.split()

    #
    shortest = len(min(words, key=len))

    print (shortest)

print (find_short("bitcoin take over the world maybe who knows perhaps"))

# alternative:
# sentence = sentence.split()  # splits the string into a list of individual words
# length = min(sentence, key=len)  # finds the shortest string in the list
# return len(length)  # returns shortest word length