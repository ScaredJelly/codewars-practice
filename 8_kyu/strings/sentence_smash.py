"""
Write a function that takes an array of words and smashes them together into a sentence
and returns the sentence. You can ignore any need to sanitize words or add punctuation,
but you should add spaces between each word. Be careful, there shouldn't be a space
at the beginning or the end of the sentence!

Example

['hello', 'world', 'this', 'is', 'great']  =>  'hello world this is great'
Assumptions

You can assume that you are only given words.
You cannot assume the size of the array.
You can assume that you do get an array.
What We're Testing

We're testing basic loops and string manipulation.

This is for beginners who are just learning loops and string manipulation.

Disclaimer

This is for beginners so we want to test basic loops and string manipulation.

"""


def smash(words):
    s = ""
    for word in words:
        s += (f"{word} ")
    return (s.rstrip())

# += means 'add to itself'
# Each loop it takes whatever the current word is and adds it to the next word
# (with a space) on the end and saves it back into the list [s]

print(smash(['hello', 'world', 'this', 'is', 'great']))