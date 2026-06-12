"""
The goal of this exercise is to convert a string to a new string where
each character in the new string is "(" if that character appears only once
in the original string, or ")" if that character appears more than once in
the original string.


Ignore capitalization when determining if a character is a duplicate.

Examples

"din"      =>  "((("
"recede"   =>  "()()()"
"Success"  =>  ")())())"
"(( @"     =>  "))(("
Notes

Assertion messages may be unclear about what they display in some languages.
If you read "...It Should encode XXX", the "XXX" is the expected result, not the input!
"""


def ConvertString(string):
    # new list to append the replaced chars into
    new_list = []

    # made it lower so it'll ignore capitalisation
    for char in string.lower():

        # if the number of the chars in the string is more than 1 - print ) for each
        if string.lower().count(char) > 1:
            new_text_2 = char.replace(char, ")")
            new_list.append(new_text_2)
        else:
            new_text = char.replace(char, "(")
            new_list.append(new_text)

    print ("".join(new_list))


print(ConvertString("Success"))



# really nice and clean version:
"""
def duplicate_encode(word):
    word = word.upper()
    result = ""
    for char in word:
        if word.count(char) > 1:
            result += ")"
        else:
            result += "("
            
    return result
            
"""