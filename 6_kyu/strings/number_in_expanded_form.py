"""
Write Number in Expanded Form

You will be given a number and you will need to return it as a string in Expanded Form. For example:

   12 --> "10 + 2"
   45 --> "40 + 5"
70304 --> "70000 + 300 + 4"
NOTE: All numbers will be whole numbers greater than 0.


"""

def expanded_form(num):
    # convert the number to a string, just in case it isn't
    num = str(num)

    # this will store our individual expanded numbers
    expanded_parts = []

    # we're going from right to left, so reverse the number
    # also, we want to count while we loop, which is a perfect
    # use-case for enumerate(). d is our digit, p is our position
    for position, digit in enumerate(reversed(num)):
        if "0" in digit:
            pass
        else:
            expanded_parts.append(
                # "Adding" strings concatenates them
                # "Multiplying" strings by a number repeats them
                digit + ("0" * position)
            )

    print (expanded_parts)

    # Now join the parts back together with "+" signs
    # Remember that we wen't backwards, so we need to
    # reverse again
    return " + ".join(reversed(expanded_parts))


print(expanded_form(80204))

