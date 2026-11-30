class Employee:
    # Q1: Constructor for basic attributes + private attribute for Q3
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.__salary = 0

    # Q3: Setter & Getter for Salary
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    def get_salary(self):
        return self.__salary

    # Q2: Display method
    def display(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.__salary)


# Execution (just like your demo test!)
e1 = Employee(101, "Sakshi")
e1.set_salary(50000)
e1.display()