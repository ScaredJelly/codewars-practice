"""
You are given a string of words and numbers. Extract the expression including:

the operator: either addition ("gains") or subtraction ("loses")
the two numbers that we are operating on
Return the result of the calculation.

Notes:

"loses" and "gains" are the only two words describing operators
No fruit debts nor bitten apples = The numbers are integers and no negatives
Examples

"Panda has 48 apples and loses 4"  -->  44
"Jerry has 34 apples and gains 6"  -->  40
"""

# someone's solution:
def calculate(strng):
    n1, n2 = (int(i) for i in strng.split() if i.isdigit())
    return n1+ (n2 if "gains" in strng else -n2)




"""
strng.split()
Splits the sentence into a list of words:
["Panda", "has", "48", "apples", "and", "loses", "4"]

if i.isdigit()
Filters that list, keeping only items that are pure numbers:
["48", "4"]

int(i) for i in ... if i.isdigit()
Converts those strings to integers as it goes — 
this is a generator expression (like a list comprehension but lazy).

n1, n2 = (...)
Unpacks the two results directly into two variables: n1 = 48, n2 = 4

n2 if "gains" in strng else -n2
A ternary expression — a one-line if/else:

If the string contains "gains" → use +n2
Otherwise (i.e. "loses") → use -n2

return n1 + (n2 if "gains" in strng else -n2)
Always adds, but makes n2 negative when needed. So:

"gains" → 48 + 4 = 52
"loses" → 48 + (-4) = 44


The clever bit: rather than branching between + and -, 
the code always does n1 + something, and just flips the sign of n2. 

It's a neat pattern worth remembering.
"""