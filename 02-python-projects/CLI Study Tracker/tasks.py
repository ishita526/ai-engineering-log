from subjects import sub

tasks = {}

def add_task():
    task = input("Enter task: ").strip()
    subj = input("Enter subject: ").strip()

    if not task:
        print("Task cannot be empty.")
        return

    if subj not in sub:
        print("Subject not found.")
        return

    if subj not in tasks:
        tasks[subj] = []

    tasks[subj].append({
        "task": task,
        "status": "Pending"
    })
    

    print(f"'{task}' added successfully under {subj}!")


def update_status():
    subj = input("Enter the subject name: ").strip()

    if subj not in tasks:
        print("No tasks found for this subject.")
        return

    task_list = tasks[subj]

    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task['task']} [{task['status']}]")

    try:
        tno = int(input("Enter the task number: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if tno < 1 or tno > len(task_list):
        print("Invalid task number.")
        return

    task_list[tno - 1]["status"] = "Completed"

    print("Task marked as completed!")
