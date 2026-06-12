"""
Given a number n, draw stairs using the letter "I", n tall and n wide, with the tallest in the top left.

For example n = 3 result in:

"I\n I\n  I"
or printed:

I
 I
  I
Another example, a 7-step stairs should be drawn like this:

I
 I
  I
   I
    I
     I
      I
"""


def draw_stairs(num_stairs):
    # drawn_stairs = []
    #
    # for stairs in range(1, num_stairs + 1):
    #     drawn_stairs.append((" " * (stairs - 1) + "I"))
    # return "\n".join(drawn_stairs)

# codewars solution:
    print ('\n'.join(' ' * i + 'I' for i in range(num_stairs)))

draw_stairs(10)

