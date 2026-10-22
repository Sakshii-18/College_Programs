#Write a Python program to create a function that accepts two positional-only arguments and returns their sum.

def positional(a,b,/):
    return a+b

print(positional(2,3))