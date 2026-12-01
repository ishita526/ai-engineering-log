tasks=[]

def add_task():
    task=input("Enter tasks: ").strip()
    tasks.append(task)
    print(f"{task} added successfully!")
