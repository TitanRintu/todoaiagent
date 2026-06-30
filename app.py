from agents.coordinator import Coordinator

def print_menu():
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. AI Recommend Next Tasks")
    print("6. Exit") 

# Print tasks
def print_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\nTodo List")
    print("-" * 60)

    for task in tasks:
        status = "✅" if task.completed else "❌"

        print(
            f"{task.id}. "
            f"{status} "
            f"{task.title} "
            f"[Priority: {task.priority}]"
        )

def main():

    coordinator = Coordinator()

    while True:

        print_menu()

        choice = input("\nChoose an option: ")

        # Add Tasks
        if choice == "1":

            title = input("Task: ")

            todo = coordinator.add_task(title)

            print(f"\nTask Added (ID={todo.id})")
        # List Tasks
        elif choice == "2":

            tasks = coordinator.list_tasks()

            print_tasks(tasks)
        # Complete tasks
        elif choice == "3":

            task_id = int(input("Task ID: "))

            coordinator.complete_task(task_id)

            print("Task Completed.")
        # Delete tasks
        elif choice == "4":

            task_id = int(input("Task ID: "))

            coordinator.delete_task(task_id)

            print("Task Deleted.")
        #Recommend Tasks
        elif choice == "5":

            print("\nThinking...\n")

            recommendation = coordinator.recommend_next_tasks()

            print(recommendation)
        # exit
        elif choice == "6":

            print("Goodbye!")

            break

        else:

            print("Invalid option.")


if __name__ == "__main__":
    main()
