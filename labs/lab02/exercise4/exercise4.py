
def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    """
    Checks if two rectangles are colliding (overlapping).
    Returns True if they overlap, False otherwise.
    """

    if (x1 + w1 <= x2 or
        x1 >= x2 + w2 or
        y1 + h1 <= y2 or
        y1 >= y2 + h2):

        return False

    else:
        return True


result = check_collision(10, 10, 50, 50, 40, 40, 50, 50)

print("Collision:", result)
