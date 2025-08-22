# Simple To-Do List Manager

def show_tasks(tasks):
    if not tasks
        print("\n✅ No tasks in your list!")
    else:
        print("\n📝 Your To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("➕ Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' added!")

def remove_task(tasks):
    show_tasks(tasks)
    if tasks:
        try:
            index = int(input("❌ Enter the task number to remove: "))
            removed = tasks.pop(index - 1)
            print(f"Task '{removed}' removed!")
        except (ValueError, IndexError):
            print("⚠️ Invalid task number!")

def main():
    tasks = []
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Try again.")

if __name__ == "__main__":
    main()
