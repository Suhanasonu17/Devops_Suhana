students = {}

while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Show all")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        grade = input("Grade: ")
        students[name] = grade

    elif choice == "2":
        name = input("Name: ")
        if name in students:
            students[name] = input("New grade: ")
        else:
            print("Student not found")

    elif choice == "3":
        for name in students:
            print(name, ":", students[name])

    elif choice == "4":
        break

    else:
        print("Wrong choice")