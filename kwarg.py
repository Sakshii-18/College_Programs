#Write a Python program to create a function that accepts any number of keyword arguments and prints them.

def my(**kwargs):
    print(kwargs["name"])
    
my(name="sakshi", age=20)