import numpy as np
# Create one-dimensional array 
marks = np.array([10,20,30,40,50])
print(marks)

# Create 2D array 
marks = np.array([[10,20,30,40,50], 
                  [11,45,67,35,50],  
                  [34,23,56,57,43],   
                  [11,22,33,44,55]   
                  ])
print(marks)

# Understanding the properties of an array 
print(marks.ndim)            #returns the dimension whether array is 1D or 2d et 
print(marks.shape)            #returns total no of rows and columns 
print(marks.size)              #total no of elements in array 
print(marks.dtype)             #returns the datatype

# Array functions 
print(np.zeros((3,3)))  #zeros will be printed in 2d form 3 col, and 3 ro 
print(np.ones((2,4)))          #2 rows, 4 col ----> 1 
print(np.arange(1,11))         #will print from 1 to 10 
print(np.arange(0,51,5))       #will print from 1 to 10 with gap of 5 (multiple 
print(np.linspace(1,100,5))    #it will divide array in 5 parts

# indexing and slicing 
print(marks[0])       #marks of first student 
print(marks[:,1])     #marks of second subject 
print(marks[1,2])     #marks of second student's third subject 
print(marks[0:2, :])   #marks of first two students
print(marks)

# Mathematical operations 
print(marks+5)       #added 5 to every student's marks 
print(marks*2)       #marks multiplied by 2 
print(marks-10) 
print(marks/2)

# Aggregation 
print(marks.sum()) 
print(marks.mean()) 
print(marks.min()) 
print(marks.max())

# Axis operation 
print(marks.mean(axis=0))        #subject wise average (column) 
print(marks.mean(axis=1))        #student wise average (row)
