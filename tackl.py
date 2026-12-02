"""
TACKL - Student Productivity & Workload Analyzer

Console-based Python project based on the features and rules documented
in the team's Milestone 1 report.

Uses only Python standard-library modules: csv, datetime, and os.
"""

import csv
import os
from datetime import date, datetime

FILE_NAME = "tasks.csv"
FIELDS = ["id", "title", "subject", "deadline", "importance",
          "estimated_hours", "status"]


def load_tasks():
    """Load saved tasks from the CSV file. Skip malformed rows."""
    tasks = []
    skipped = 0

    if not os.path.exists(FILE_NAME):
        return tasks, skipped

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    task = {
                        "id": int(row["id"]),
                        "title": row["title"].strip(),
                        "subject": row["subject"].strip(),
                        "deadline": datetime.strptime(
                            row["deadline"], "%Y-%m-%d"
                        ).date(),
                        "importance": int(row["importance"]),
                        "estimated_hours": float(row["estimated_hours"]),
                        "status": row["status"].strip()
                    }
                    if (not task["title"] or not task["subject"]
                            or task["importance"] not in range(1, 6)
                            or not (0 < task["estimated_hours"] <= 100)
                            or task["status"] not in ("Pending", "Done")):
                        raise ValueError("Invalid task values")
                    tasks.append(task)
                except (KeyError, TypeError, ValueError):
                    skipped += 1
    except (OSError, csv.Error):
        print("Warning: tasks.csv could not be read.")

    return tasks, skipped


def save_tasks(tasks):
    """Save all tasks to the CSV file."""
    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for task in tasks:
                row = task.copy()
                row["deadline"] = row["deadline"].strftime("%Y-%m-%d")
                writer.writerow(row)
    except OSError:
        print("Error: tasks could not be saved.")


def get_next_id(tasks):
    """Generate the next available task ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def get_urgency(days_left):
    """Return urgency based on the number of days until the deadline."""
    if days_left < 0:
        return 6
    if days_left <= 1:
        return 5
    if days_left <= 3:
        return 4
    if days_left <= 7:
        return 3
    if days_left <= 14:
        return 2
    return 1


def calculate_priority(task):
    """Calculate the priority score using urgency and importance."""
    days_left = (task["deadline"] - date.today()).days
    urgency = get_urgency(days_left)
    score = urgency * 2 + task["importance"]
    return days_left, urgency, score


def get_level(score):
    """Convert a priority score into HIGH, MEDIUM, or LOW."""
    if score >= 13:
        return "HIGH"
    if score >= 9:
        return "MEDIUM"
    return "LOW"


def is_better(task_a, task_b):
    """Check whether task_a should appear before task_b."""
    days_a, _, score_a = calculate_priority(task_a)
    days_b, _, score_b = calculate_priority(task_b)

    if score_a != score_b:
        return score_a > score_b
    return task_a["deadline"] < task_b["deadline"]


def rank_tasks(tasks):
    """Selection-sort pending tasks by priority score, then deadline."""
    pending = [task for task in tasks if task["status"] == "Pending"]

    for i in range(len(pending)):
        best_index = i
        for j in range(i + 1, len(pending)):
            if is_better(pending[j], pending[best_index]):
                best_index = j
        pending[i], pending[best_index] = pending[best_index], pending[i]

    return pending


def read_nonempty(prompt):
    """Keep asking until a non-empty text value is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: this field cannot be empty.")


def read_importance():
    """Read importance as an integer from 1 to 5."""
    while True:
        try:
            value = int(input("Importance (1 = low, 5 = very high): "))
            if 1 <= value <= 5:
                return value
            print("Error: importance must be between 1 and 5.")
        except ValueError:
            print("Error: enter a whole number from 1 to 5.")


def read_hours():
    """Read estimated hours greater than 0 and at most 100."""
    while True:
        try:
            value = float(input("Estimated hours needed: "))
            if 0 < value <= 100:
                return value
            print("Error: hours must be greater than 0 and at most 100.")
        except ValueError:
            print("Error: enter a valid number of hours.")


def read_deadline():
    """Read a valid calendar date in YYYY-MM-DD format."""
    while True:
        value = input("Deadline (YYYY-MM-DD): ").strip()
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            print("Error: enter a valid date in YYYY-MM-DD format.")


def add_task(tasks):
    """Collect task details, add the task, and save."""
    print("\n--- Add New Task ---")
    task = {
        "id": get_next_id(tasks),
        "title": read_nonempty("Task title: "),
        "subject": read_nonempty("Subject: "),
        "deadline": read_deadline(),
        "importance": read_importance(),
        "estimated_hours": read_hours(),
        "status": "Pending"
    }
    tasks.append(task)
    save_tasks(tasks)
    _, _, score = calculate_priority(task)
    print(f"Task #{task['id']} added. Priority score = {score} "
          f"({get_level(score)}).")


def view_all_tasks(tasks):
    """Display all saved tasks."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Title':<22} {'Subject':<14} {'Deadline':<12} "
          f"{'Left':<8} {'Imp':<4} {'Hrs':<6} {'Score':<7} "
          f"{'Level':<8} {'Status'}")
    print("-" * 105)

    for task in tasks:
        if task["status"] == "Pending":
            days_left, _, score = calculate_priority(task)
            if days_left < 0:
                left = f"{abs(days_left)}d overdue"
            elif days_left == 0:
                left = "today"
            else:
                left = f"{days_left}d"
            level = get_level(score)
            score_text = str(score)
        else:
            left = "-"
            level = "-"
            score_text = "-"

        print(f"{task['id']:<4} {task['title'][:21]:<22} "
              f"{task['subject'][:13]:<14} "
              f"{task['deadline'].isoformat():<12} {left:<8} "
              f"{task['importance']:<4} {task['estimated_hours']:<6.1f} "
              f"{score_text:<7} {level:<8} {task['status']}")


def show_priority_list(tasks):
    """Display pending tasks in priority order."""
    print("\n--- Priority List (What to do first) ---")
    pending = rank_tasks(tasks)

    if not pending:
        print("No pending tasks.")
        return

    print(f"{'Rank':<6} {'ID':<5} {'Title':<23} {'Left':<10} "
          f"{'Urgency':<9} {'Score':<8} {'Level'}")
    print("-" * 78)

    for rank, task in enumerate(pending, start=1):
        days_left, urgency, score = calculate_priority(task)
        if days_left < 0:
            left = f"{abs(days_left)}d overdue"
        elif days_left == 0:
            left = "today"
        else:
            left = f"{days_left}d"
        print(f"{rank:<6} {task['id']:<5} {task['title'][:22]:<23} "
              f"{left:<10} {urgency:<9} {score:<8} {get_level(score)}")

    first = pending[0]
    print(f"\nSuggestion: start with '{first['title']}' "
          f"({first['subject']}).")


def mark_done(tasks):
    """Mark a pending task as completed using its ID."""
    print("\n--- Mark Task as Done ---")
    if not tasks:
        print("No tasks are available.")
        return

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Error: enter a valid task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Done":
                print("This task is already marked as Done.")
            else:
                task["status"] = "Done"
                save_tasks(tasks)
                print(f"Task #{task_id} ({task['title']}) marked as Done.")
            return

    print("Error: task ID not found.")


def main():
    tasks, skipped = load_tasks()
    if skipped:
        print(f"Warning: {skipped} invalid CSV row(s) were skipped.")

    while True:
        print("\n===== TACKL - Student Productivity & Workload Analyzer =====")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Priority List (what to do first)")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_all_tasks(tasks)
        elif choice == "3":
            show_priority_list(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye! Your tasks are saved in tasks.csv.")
            break
        else:
            print("Invalid menu choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
