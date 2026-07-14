tasks = []

while True:
    print("\n" + "=" * 40)
    print("         TO-DO LIST")
    print("=" * 40)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # Add Task
    if choice == "1":
        task = input("Enter Task: ")
        tasks.append({"task": task, "status": "Pending"})
        print("Task Added Successfully!")

    # View Tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No Tasks Available!")
        else:
            print("\n------ Your Tasks ------")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']} - [{t['status']}]")

    # Update Task
    elif choice == "3":
        if len(tasks) == 0:
            print("No Tasks Available!")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']}")

            num = int(input("Enter Task Number to Update: "))

            if 1 <= num <= len(tasks):
                new_task = input("Enter New Task: ")
                tasks[num - 1]["task"] = new_task
                print("Task Updated Successfully!")
            else:
                print("Invalid Task Number!")

    # Delete Task
    elif choice == "4":
        if len(tasks) == 0:
            print("No Tasks Available!")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']}")

            num = int(input("Enter Task Number to Delete: "))

            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task Deleted Successfully!")
            else:
                print("Invalid Task Number!")

    # Mark Task as Completed
    elif choice == "5":
        if len(tasks) == 0:
            print("No Tasks Available!")
        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']} - [{t['status']}]")

            num = int(input("Enter Task Number to Mark Completed: "))

            if 1 <= num <= len(tasks):
                tasks[num - 1]["status"] = "Completed"
                print("Task Marked as Completed!")
            else:
                print("Invalid Task Number!")

    # Exit
    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid Choice! Please Try Again.")