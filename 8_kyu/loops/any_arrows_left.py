"""
Check your arrows

You have a quiver of arrows, but some have been damaged.

The quiver contains arrows with an optional range information
(different types of targets are positioned at different ranges), so each item is an arrow.

You need to verify that you have some good ones left, in order to prepare for battle:

anyArrows([{'range': 5}, {'range': 10, 'damaged': True}, {'damaged': True}])
If an arrow in the quiver does not have a damaged status, it means it's new.

The expected result is a boolean, indicating whether you have any good arrows left.
"""

def any_arrows(arrows):
    for arrow in arrows:  # for any arrows in a quiver of arrows check:
        if 'damaged' not in arrow:  # if an arrow doesn't have the key 'damaged'
            return True
        elif not arrow['damaged']:  # or if it has but it is False
            return True
    return False

# alternative:
# def check_arrow(arrow):
#     if 'damaged' not in arrow:
#         return True
#     elif arrow['damaged'] == False:
#         return True
#     else:
#         return False