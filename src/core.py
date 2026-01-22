def show_tasks(tasks):
   if not tasks:
     print("no tasks yet!")
   for i, task in enumerate(tasks, start=1):
     status = "completed" if task ["done"] else "not completed"
     print(f"(i), [{status} {task["title"]}]")

def add_task(tasks):
   title = input("task name: ").strip()
   if title:
     tasks.append({"title": title, "done": False})
     print(f"Added: {title}")

def mark_done(tasks):
    idx= int(input("task number: ")) - 1
    tasks [idx] ["done"] = True
    print(f"Marked Done: {tasks[idx]["title"]}")

def delete_task(tasks):
    idx= int(input("task number: ")) - 1
    removed = tasks.pop(idx)
    print(f"Deleted: {removed["title"]}") 