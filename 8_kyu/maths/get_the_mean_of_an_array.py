"""
It's the academic year's end, fateful moment of your school report.
The averages must be calculated. All the students come to you and entreat you to calculate their average for them.
Easy ! You just need to write a script.

Return the average of the given array rounded down to its nearest integer.

The array will never be empty.
"""


import math

def get_average(marks):
    average_marks = sum(marks) / len(marks)

    # The math. floor() method rounds a number DOWN to the nearest integer, if necessary, and returns the result.
    # To round a number UP to the nearest integer, look at the math. ceil() method.
    return (math.floor(average_marks))