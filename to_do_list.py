import json as j
import os


def load_tasks():
    if not os.path.exists("tasks.json"):
        return {"tasks": [], "priorities": []}
    with open("tasks.json", "r", encoding="utf-8") as f:
        return j.load(f)


def save_tasks(data):
    with open("tasks.json", "w", encoding="utf-8") as f:
        j.dump(data, f, indent=4, ensure_ascii=False)
    print("List has been saved")

data = load_tasks()
tasks = data["tasks"]
priority = data["priorities"]

while True:
    user = input('\n1-add\n2-delete\n3-view\n4-exit\n')

    data_to_save = {"tasks": tasks, "priorities": priority}

    if user == "1":
        tasks.append(input("name of task: "))
        priority.append(input("priority: "))
        save_tasks(data_to_save)
        print(f'Your tasks: {tasks} \nPriorities: {priority}')

    elif user == "2":
        a = int(input("number of task (starting from 0): "))
        if 0 <= a < len(tasks):
            tasks.pop(a)
            priority.pop(a)
            save_tasks(data_to_save)
        else:
            print("Invalid index!")

    elif user == "3":
        print(f"Your tasks: {tasks} \nPriorities: {priority}")

    elif user == "4":
        break
    else:
        print("Try again, it is invalid option")