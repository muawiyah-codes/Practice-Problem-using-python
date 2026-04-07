# Program to sort employee records by salary

# Sample employee dictionary
employees = {
    "101": {"Name": "Amit", "Salary": 50000},
    "102": {"Name": "Rahul", "Salary": 60000},
    "103": {"Name": "Priya", "Salary": 55000}
}

# Sorting employees by salary
sorted_employees = sorted(employees.items(), key=lambda x: x[1]["Salary"])

# Display sorted records
print("\nEmployees sorted by salary (ascending):")
for emp_id, details in sorted_employees:
    print("ID:", emp_id, "| Name:", details["Name"], "| Salary:", details["Salary"])