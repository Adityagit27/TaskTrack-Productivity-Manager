from datetime import datetime
import csv
import os
import matplotlib.pyplot as plt
tasks = []
file_name = os.path.join(os.path.dirname(__file__), "tasks.csv")


def save_tasks():
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "name", "status", "date", "completed_date"
        ])
        writer.writeheader()
        writer.writerows(tasks)


def load_tasks():
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            reader = csv.DictReader(file)

            for task in reader:
                tasks.append(task)


load_tasks()
def add_task():
    name = input("Enter task name: ")

    if name.strip() == "":
        print("Task name cannot be empty.")
        return

    task = {
        "name": name,
        "status": "Pending",
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    tasks.append(task)
    save_tasks()
    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n----- YOUR TASKS -----")

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task['name']} | {task['status']} | {task['date']}")
def complete_task():
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["status"] = "Completed"
            tasks[number - 1]["completed_date"] = datetime.now().strftime("%Y-%m-%d")
            save_tasks()
            print("Task completed successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Enter a valid number.")


def delete_task():
    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            save_tasks()
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Enter a valid number.")
def productivity_report():
    total = len(tasks)
    completed = 0

    for task in tasks:
        if task["status"] == "Completed":
            completed += 1

    pending = total - completed

    if total > 0:
        percentage = (completed / total) * 100
    else:
        percentage = 0

    print("\n----- PRODUCTIVITY REPORT -----")
    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print(f"Completion Rate: {percentage:.2f}%")
def show_charts():
    if not tasks:
        print("No tasks available.")
        return

    completed = 0
    daily = {}

    for task in tasks:
        if task["status"] == "Completed":
            completed += 1

            date = task.get("completed_date") or task["date"]
            daily[date] = daily.get(date, 0) + 1

    pending = len(tasks) - completed

    plt.figure(figsize=(6, 5))
    plt.pie(
        [completed, pending],
        labels=["Completed", "Pending"],
        autopct="%1.1f%%",
        colors=["green", "orange"]
    )
    plt.title("Task Completion Status")
    plt.show()

    if daily:
        dates = sorted(daily)
        counts = [daily[date] for date in dates]

        plt.figure(figsize=(7, 5))
        plt.bar(dates, counts, color="skyblue")
        plt.xlabel("Date")
        plt.ylabel("Completed Tasks")
        plt.title("Daily Productivity Trend")
        plt.tight_layout()
        plt.show()       
print("=" * 40)
print("     TASKTRACK - PRODUCTIVITY MANAGER")
print("=" * 40)

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Productivity Report")
    print("6. Show Charts")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        productivity_report()

    elif choice == "6":
         show_charts()

    elif choice == "7":
        print("Thank you for using TaskTrack!")
        break

    else:
        print("Invalid choice. Try again.")