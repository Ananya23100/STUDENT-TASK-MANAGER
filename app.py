tasks = []

def display_tasks():
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def main():
    while True:
        print("\n--- Student Task Manager ---")
        print("1. View Tasks")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            display_tasks()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()