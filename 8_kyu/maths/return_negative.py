def make_negative( number ):
    if number < 0:
        return number
    if number > 0:
        return -number
    elif number == 0:
        return 0

    # -abs() does two things combined:
    # abs(number) makes the number positive (e.g. 5 stays 5)
    # the - in front then makes it negative (e.g. 5 becomes -5)
    # simple solution: return -abs(number)