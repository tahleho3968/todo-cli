# todo.py - Simple To-Do List CLI App

tasks = []

def add_priority():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("\n🔢 Enter task number to set priority: "))
        if 1 <= num <= len(tasks):
            tasks[num-1]["priority"] = "HIGH"
            print(f"⭐ '{tasks[num-1]['name']}' marked as HIGH priority!")
        else:
            print("❌ Invalid task number")
    except ValueError:
        print("❌ Please enter a number")

def show_menu():
    print("\n" + "="*40)
    print("       📋 MY TO-DO LIST")
    print("="*40)
    print("1. View all tasks")
    print("2. Add a task")
    print("3. Mark task as done")
    print("4. Delete a task")
    print("5. Exit")
    print("6. Set priority")
    print("-"*40)

def view_tasks():
    if not tasks:
        print("\n✅ No tasks! You're all caught up!")
        return
    print("\n📌 YOUR TASKS:")
    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "⬜"
        print(f"  {i}. {status} {task['name']}")

def add_task():
    task_name = input("\n✏️  Enter task: ")
    tasks.append({"name": task_name, "done": False})
    print(f"✅ Task added: '{task_name}'")

def mark_done():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("\n🔢 Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            tasks[num-1]["done"] = True
            print(f"✅ '{tasks[num-1]['name']}' marked as done!")
        else:
            print("❌ Invalid task number")
    except ValueError:
        print("❌ Please enter a number")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("\n🗑️  Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print(f"🗑️  Deleted: '{removed['name']}'")
        else:
            print("❌ Invalid task number")
    except ValueError:
        print("❌ Please enter a number")

# Main program
while True:
    show_menu()
    choice = input("👉 Choose an option (1-5): ")

    if choice == '1':
        view_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        mark_done()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("\n👋 Goodbye! Have a productive day!")
    elif choice == '6':
        add_priority()
        break
    else:
        print("❌ Invalid choice. Please try again.")

    input("\nPress Enter to continue...")