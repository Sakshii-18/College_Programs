#accept a no. and return a table
def table(num):
    table =0
    for i in range(1,11):
        table = num * i
        print(num ,"*",i, "=" ,table)
    
table(5)