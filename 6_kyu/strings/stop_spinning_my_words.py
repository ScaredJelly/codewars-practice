'''
Write a function that takes in a string of one or more words, and returns the same string,
but with all words that have five or more letters reversed (just like the name of this kata).
Strings passed in will consist of only letters and spaces. Spaces will be included only when more than one word is present.

Examples:

"Hey fellow warriors"  --> "Hey wollef sroirraw"
"This is a test        --> "This is a test"
"This is another test" --> "This is rehtona test"
'''


def spin_words(sentence):
    # append all the words longer than 5 chars to this list
    new_words = []

    # split the sentence in the loop
    for word in sentence.split():

        if len(word) >= 5:

            # take the 'word' and reverse it here when it gets to it in the loop/list
            word = word[::-1]

        new_words.append(word)

    # join the list into a sentence again to get our new string
    reversed = " ".join(new_words)
    print (reversed)


spin_words("Hey fellow warriors")