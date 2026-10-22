#Write a Python program to create a function that accepts any number of numbers and prints their sum.

def add(*args):
    sum = 0
    for n in args:
        sum +=n
    return sum

print(add(10,20,30))