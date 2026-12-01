from subjects import add_sub, sub
from tasks import add_task, tasks

print("Hieeee")
print("Welcome to Study Tracker CLI.")

while True:
    print("--Menu--")
    print("1. Add subject")
    print("2. view subject")
    print("3. add task")
    print("4. view task" )
    print("5. Exit")

    choice=input("Enter the choice: ")

    match choice: 
        case "1": 
            add_sub()
        case "2":
            for index,subject in enumerate(sub,start=1):
                print(f"{index}. {subject}")
        case "3":
            add_task()
        case "4":
            for index,task in enumerate(tasks,start=1):
                print(f"{index}. {task}")
        case "5":
            print("Thank you!")
            break
        case _:
            print("Invalid choice.")

    