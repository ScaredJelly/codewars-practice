"""
Complete the solution so that the function will break up camel casing, using a space between words.

Example

"camelCasing"  =>  "camel Casing"
"identifier"   =>  "identifier"
""             =>  ""
"""

# list comprehension:
# def solution(string):
#     return(''.join([' ' + s if s.isupper() else s for s in string]).lstrip())


# Split a CamelCase string into space-separated words.

# For each character, prepend a space if it's uppercase, otherwise keep it as-is.

# Join all characters back into one string, then strip the leading space

# that was added to the first capital letter.

def solution(string):
    result = []

    for s in string:
        if s.isupper():
            result.append(' ' + s)  # Add a space before capital letters
        else:
            result.append(s)        # Leave lowercase letters as-is

    joined = ''.join(result)        # Stick all the characters back together
    return joined.lstrip()          # Remove the leading space from the first capital letter


print (solution("camelCasing"))