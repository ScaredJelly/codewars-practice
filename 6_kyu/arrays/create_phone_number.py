"""
Write a function that accepts an array of 10 integers (between 0 and 9),
that returns a string of those numbers in the form of a phone number.

Example

create_phone_number([1, 2, 3, 4, 5, 6, 7, 8, 9, 0]) # => returns "(123) 456-7890"
The returned format must be correct in order to complete this challenge.

Don't forget the space after the closing parentheses!
"""

def create_phone_number(number):
    # initialise a new sentence to add it to
    string_of_numbers = ""

    # loop through, then turn the number into a string and add to the sentence
    for num in number:
        string_of_numbers += str(num)

    # concatenate the string
    print ("(" + string_of_numbers[0:3] + ")" + " " + string_of_numbers[3:6] + "-" + string_of_numbers[6:10])


create_phone_number([1, 2, 3, 4, 5, 6, 7, 8, 9, 0])



# alternative:
# def create_phone_number(n):
     # Use format string to create a number
#     return '({}{}{}) {}{}{}-{}{}{}{}'.format(*n)