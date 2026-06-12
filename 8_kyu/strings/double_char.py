"""
Given a string, you have to return a string in which each character (case-sensitive) is repeated once.

Examples (Input -> Output):

* "String"      -> "SSttrriinngg"
* "Hello World" -> "HHeelllloo  WWoorrlldd"
* "1234!_ "     -> "11223344!!__  "
"""

def double_char(s):
    new_sentence = []

    for char in s:
        new_sentence.append(char*2)

    return "".join(new_sentence)


print (double_char("String"))

# alternative:
# result = ''
# for char in s:
#     result += char * 2
# return result