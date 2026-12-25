tasks = []

while True:

    print("\n===== TODO APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark as Completed")
    print("6. Pending Tasks")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        title = input("Enter task title: ")
        description = input("Enter task description: ")

        task = {
            "title": title,
            "description": description,
            "status": "Pending"
        }

        tasks.append(task)

        print("Task added successfully!")

    elif choice == 2:

        if len(tasks) == 0:
            print("No tasks available")

        else:
            for i, task in enumerate(tasks, start=1):

                print("\nTask Number:", i)
                print("Title:", task["title"])
                print("Description:", task["description"])
                print("Status:", task["status"])

    elif choice == 3:

        task_number = int(input("Enter task number to update: "))

        if 1 <= task_number <= len(tasks):

            tasks[task_number - 1]["title"] = input("Enter new title: ")
            tasks[task_number - 1]["description"] = input("Enter new description: ")

            print("Task updated successfully!")

        else:
            print("Invalid task number")

    elif choice == 4:

        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(tasks):

            tasks.pop(task_number - 1)

            print("Task deleted successfully!")

        else:
            print("Invalid task number")

    elif choice == 5:

        task_number = int(input("Enter task number: "))

        if 1 <= task_number <= len(tasks):

            tasks[task_number - 1]["status"] = "Completed"

            print("Task marked as completed!")

        else:
            print("Invalid task number")

    elif choice == 6:

        pending_found = False

        for task in tasks:

            if task["status"] == "Pending":
                print(task["title"])
                pending_found = True

        if pending_found == False:
            print("No pending tasks")

    elif choice == 7:

        print("Thank you for using TODO Application!")
        break

    else:
        print("Invalid choice")
