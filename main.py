import json
import os

# File to persist tasks
DB_FILE = "todo_list.json"

def load_tasks():
    """Loads tasks from the JSON file."""
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Saves the task list to the JSON file."""
    try:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"Error saving file: {e}")

def add_task(tasks):
    """Adds a new task with an optional tag."""
    title = input("Enter task description: ")
    tag = input("Enter tag (e.g., Work, Personal) or leave blank: ")
    
    task = {
        "title": title,
        "done": False,
        "tag": tag if tag else "General"
    }
    
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")

def view_tasks(tasks):
    """Displays all current tasks."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    
    print("\n--- Current Tasks ---")
    for i, task in enumerate(tasks, 1):
        status = "✅" if task['done'] else "❌"
        print(f"{i}. [{status}] {task['title']} (Tag: {task['tag']})")

def mark_done(tasks):
    """Marks a specific task as completed."""
    view_tasks(tasks)
    if not tasks:
        return
        
    try:
        idx = int(input("Enter task number to mark as done: ")) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]['done'] = True
            save_tasks(tasks)
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    """Removes a task from the list."""
    view_tasks(tasks)
    if not tasks:
        return
        
    try:
        idx = int(input("Enter task number to delete: ")) - 1
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            save_tasks(tasks)
            print(f"Deleted task: '{removed['title']}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    """Main menu loop."""
    tasks = load_tasks()
    
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Done")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ")
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid selection, please try again.")

if __name__ == "__main__":
    main()