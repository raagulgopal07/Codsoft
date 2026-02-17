tasks = []
def display_menu():
    print("\n--- TO DO LIST ---")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Exit")
while True:
    display_menu()
    try:
        choice = int(input("Choose an option: "))
    except ValueError:
        print("Please enter a valid number.")
        continue
    if choice == 1:
        task_name = input("Enter the task: ")
        tasks.append(task_name)
        print("Task added.")
    elif choice == 2:
        if not tasks:
            print("Your to-do list is empty.")
        else:
            print("\nTasks:")
            for index, item in enumerate(tasks, 1):
                print(index, "-", item)
    elif choice == 3:
        if not tasks:
            print("No tasks to update.")
            continue
        task_num = int(input("Enter task number to edit: "))
        if 1 <= task_num <= len(tasks):
            updated_task = input("Enter updated task: ")
            tasks[task_num - 1] = updated_task
            print("Task updated.")
        else:
            print("Task number not found.")
    elif choice == 4:
        if not tasks:
            print("No tasks to delete.")
            continue
        task_num = int(input("Enter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"Removed task: {removed}")
        else:
            print("Task number not found.")
    elif choice == 5:
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
