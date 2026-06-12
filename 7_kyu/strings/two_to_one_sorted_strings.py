"""
Take 2 strings s1 and s2 including only letters from a to z.

Return a new sorted string (alphabetical ascending),

the longest possible, containing distinct letters -

each taken only once - coming from s1 or s2.

Examples:

a = "xyaabbbccccdefww"
b = "xxxxyyyyabklmopq"
longest(a, b) -> "abcdefklmopqwxy"

a = "abcdefghijklmnopqrstuvwxyz"
longest(a, a) -> "abcdefghijklmnopqrstuvwxyz"
"""

def longest(a1, a2):

    # counts1 = {}
    # for char in a1:
    #     counts1[char] = counts1.get(char, 0) + 1
    #
    # counts2 = {}
    # for char in a2:
    #     counts2[char] = counts2.get(char, 0) + 1
    #
    #
    # s1 = []
    # s2 = []
    #
    # for key,value in counts1.items():
    #     if key not in s2:
    #         s1.append(key)
    #
    # for key,value in counts2.items():
    #     if key not in s1:
    #         s2.append(key)
    #
    # print (counts1)
    # print (counts2)
    # print (s1)
    # print (s2)
    #
    # s3 = s1 + s2
    # s3.sort()
    # print (s3)
    #
    # separator = ""
    # final_sentence = separator.join(s3)
    # print (final_sentence)


# alternative option: so easy lol
    return "".join(sorted(set(a1 + a2)))


print(longest("inmanylanguages", "theresapairoffunctions"))