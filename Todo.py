while True:
    print("\n1. Add Task  2. View Tasks  3. Exit")
    choice = input("Choose an option (1/2/3): ")

    if choice == "1":
        task = input("Enter new task: ")
        with open("tasks.txt", "a") as f:
            f.write(task + "\n")
        print("Task added!")
    elif choice == "2":
        print("\n--- Your Tasks ---")
        try:
            with open("tasks.txt", "r") as f:
                print(f.read())
        except FileNotFoundError:
            print("No tasks found yet.")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
