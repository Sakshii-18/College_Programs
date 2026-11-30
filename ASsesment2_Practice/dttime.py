from datetime import datetime, date

# 1. Get current date and time
now = datetime.now()
print("Current Date & Time:", now)

# 2. Get only today's date
today = date.today()
print("Today's Date:", today)
print("Year:", today.year, "| Month:", today.month, "| Day:", today.day)

# 3. Format date nicely using strftime()
formatted = now.strftime("%d-%m-%Y %H:%M:%S")
print("Formatted:", formatted)


# 4. Using datetime inside our Employee class
class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.joined_on = date.today()       # Automatically records today's date!

    def display(self):
        print("ID:", self.emp_id, "| Name:", self.name, "| Joined:", self.joined_on)


e1 = Employee(101, "Sakshi")
e1.display()