class Employee:
    def __init__(self, emp_id, name,salary):
        self.emp_id = emp_id
        self.name = name
        self.__salary = 0
        self.salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            print("Invalid Salary")

    def display(self):
        print("----------------------")
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.__salary)


# Taking user input from terminal
emp_id = int(input("Enter Employee ID: "))
name = input("Enter Name: ")
sal = float(input("Enter Salary: "))

e1 = Employee(emp_id, name,sal)
print(e1.salary) 
# e1.salary = sal          # Calls @salary.setter automatically
# print("Salary:", e1.salary)  # Calls @property getter automatically
e1.display()