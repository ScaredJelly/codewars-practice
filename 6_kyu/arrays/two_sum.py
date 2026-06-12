def TwoSum(array, target):

    # Loop through the array, getting both the index and value of each number
    for index1, number in enumerate(array):

        # For each number, loop through the entire array again to get a second number to compare it with
        for index2, other_number in enumerate(array):

            # Check that the two numbers add up to the target AND that we're not comparing a number with itself
            if number + other_number == target and index1 != index2:

                # If both conditions are met, return the two indexes as a tuple
                return index1, index2


# Function parameters — array and target are handed to you, no need to extract them!!
# Nested loops — a loop inside a loop to check every possible pair
# enumerate() — lets you access both the index and value while looping
# Guard conditions — making sure you don't pair a number with itself