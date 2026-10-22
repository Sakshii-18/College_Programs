#Write a Python program to create a function that accepts two keyword-only arguments and returns their product.

def product(*,a,b):
    return a*b

print(product(a=3,b=9))