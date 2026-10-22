#Write a Python program using name as a normal positional argument and **kwargs for additional details. Print the name and all additional details.

def my(name,**kwargs):
    print(name, "" , kwargs)
    
my("Sakshi" , age=20 , city = "pune")