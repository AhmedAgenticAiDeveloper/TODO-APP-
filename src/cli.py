from src.core import show_tasks, add_task, mark_done, delete_task
from src.storage import load_tasks, save_tasks

def run_cli():
    tasks = load_tasks()




    while True:
        print(""" 
        ==== Todo List CLi ====
        1)Show Tasks
        2)Add Tasks
        3)Mark Down Tasks
        4)Delete Tasks
        0)Exit
        """) # a = read, c = create, u = update, d = delete

        choice = input("Pick an option:")
    

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "0":
            save_tasks(tasks)
            print("Tasks Saved Successfully")
            break
        else:
            print("Invalid Option")   