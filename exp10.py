# CRUD operations on student marks list

marks = []

def display_menu():
    print("\n--- Student Marks CRUD ---")
    print("1. Create (Add marks)")
    print("2. Read (View marks)")
    print("3. Update (Modify marks)")
    print("4. Delete (Remove marks)")
    print("5. Exit")

while True:
    display_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        m = float(input("Enter marks to add: "))
        marks.append(m)
        print("Marks added successfully.")

    elif choice == '2':
        if len(marks) == 0:
            print("No marks available.")
        else:
            print("Student Marks:", marks)

    elif choice == '3':
        if len(marks) == 0:
            print("No marks to update.")
        else:
            index = int(input("Enter index to update: "))
            if 0 <= index < len(marks):
                new_value = float(input("Enter new marks: "))
                marks[index] = new_value
                print("Marks updated successfully.")
            else:
                print("Invalid index.")

    elif choice == '4':
        if len(marks) == 0:
            print("No marks to delete.")
        else:
            index = int(input("Enter index to delete: "))
            if 0 <= index < len(marks):
                removed = marks.pop(index)
                print("Removed marks:", removed)
            else:
                print("Invalid index.")

    elif choice == '5':
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please try again.")