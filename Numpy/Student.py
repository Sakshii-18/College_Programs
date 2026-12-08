import numpy as np 
students = np.array(["Sakshi", "Minakshi", "Darshana", "Dev", "Harshit"]) 
print(students)

marks = np.array([[45,35,67,89,65],   
                  [43,54,76,98,32],    
                  [91,83,74,92,84],   
                  [39, 28, 61, 62, 48],
                   [16, 27, 38, 49, 60]]) 
print(marks)

# --- Student Marks Analysis ---

# Subject wise avg
sub_avg = marks.mean(axis=1)
print(sub_avg)

# Number of failed students
failed = (marks < 40).sum(axis=1)
print(failed)

# Students needs support
sup = students[stud_avg < 50]
print(sup)

# Highest marks in each subject
high = marks.max(axis=0)
print(high)

# Lowest marks in each subject
high = marks.min(axis=0)
print(high)

# Find the total marks obtained by each student
total = marks.sum(axis=1)          # student = axis=1, subject = axis = 0
print("Total marks: ", total)
for i in range(len(students)):
    print(students[i], total[i])

# Identify students scoring above 75% average
student_avg = marks.mean(axis=1)
print("Students averages: ", student_avg)
top_student = students[student_avg > 75]
print("Students scoring above 75% average : ", top_student)

# Add grace marks without allowing any marks to exceed 100


