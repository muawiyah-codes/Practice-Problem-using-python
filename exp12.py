# Program to search employee details by ID

# Sample dictionary with employee data
employees = {
    "101": {"Name": "Amit", "Salary": 50000},
    "102": {"Name": "Rahul", "Salary": 60000},
    "103": {"Name": "Priya", "Salary": 55000}
}

# Input employee ID to search
search_id = input("Enter Employee ID to search: ")

# Searching in dictionary
if search_id in employees:
    print("\nEmployee Found!")
    print("ID:", search_id)
    print("Name:", employees[search_id]["Name"])
    print("Salary:", employees[search_id]["Salary"])
else:
    print("\nEmployee not found.")