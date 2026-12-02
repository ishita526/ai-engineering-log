from subjects import add_sub, sub
from tasks import add_task, tasks,update_status
from storage import save_data, load_data

saved_data = load_data()

if saved_data is not None:
    sub[:] = saved_data.get("subjects", [])
    tasks.update(saved_data.get("tasks", {}))

print("Loaded subjects:", sub)
print("Loaded tasks:", tasks)

def save_current_data():
    data = {
        "subjects": sub,
        "tasks": tasks
    }
    save_data(data)

print("Hieeee")
print("Welcome to Study Tracker CLI.")

while True:
    print("--Menu--")
    print("1. Add subject")
    print("2. view subject")
    print("3. add task")
    print("4. view task" )
    print("5. Update status")
    print("6. Exit")

    choice=input("Enter the choice: ")

    match choice: 
        case "1": 
            add_sub()
            save_current_data()

        case "2":
            for index,subject in enumerate(sub,start=1):
                print(f"{index}. {subject}")
        case "3":
            add_task()
            save_current_data()

        case "4":
            if not tasks:
                print("No tasks added yet.")
            else:
                print("\n--- Your Tasks ---")

            for subject, task_list in tasks.items():
                print(f"\n{subject}:")

                for index, task in enumerate(task_list, start=1):
                    print(f"  {index}. {task["task"]}"
                          f"[{task["status"]}]")
        case "5":
            update_status()
            save_current_data()

        case "6":
            print("Thank you!")
            break
        case _:
            print("Invalid choice.")



    