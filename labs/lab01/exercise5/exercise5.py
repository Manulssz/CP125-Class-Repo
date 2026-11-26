# Lab 01 Exercise 5: Triangle Checker
def is_valid_triangle(a, b, c):
    if a+b>c:
        if a+c>b:
            if b+c>a:
                return True
    return False