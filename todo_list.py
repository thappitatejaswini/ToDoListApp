tasks = []

while True:
    print("\n1.Add Task")
    print("2.View Tasks")
    print("3.Remove Task")
    print("4.Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        task = input("Enter Task: ")
        tasks.append(task)
        print("Task Added")

    elif choice == 2:
        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            print(i, task)

    elif choice == 3:
        task = input("Enter Task To Remove: ")

        if task in tasks:
            tasks.remove(task)
            print("Task Removed")
        else:
            print("Task Not Found")

    elif choice == 4:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
