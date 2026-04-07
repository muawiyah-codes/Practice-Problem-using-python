# Program to store employee details using dictionary

# Creating dictionary
employee = {}

# Taking input
emp_id = input("Enter Employee ID: ")
name = input("Enter Employee Name: ")
salary = float(input("Enter Employee Salary: "))

# Storing data in dictionary
employee["ID"] = emp_id
employee["Name"] = name
employee["Salary"] = salary

# Displaying dictionary
print("\nEmployee Details:")
print(employee)