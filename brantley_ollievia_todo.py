import argparse


parser = argparse.ArgumentParser(description="A simple todo list")


parser.add_argument("-d", "--display", help="Display todos/tasks in a todo list", action='store_true')
parser.add_argument("-c", "--category", help="Category for the new task", default=None)
parser.add_argument("-a", "--add", help="Adds a new task to a todo list")
parser.add_argument("-u", "--update", help="Pick a task to update in a list", type=int)
parser.add_argument("-s", "--status", help="Gives a status to your task", choices=["Incomplete", "In Progress", "Complete"])

args = parser.parse_args()



tasks = []
try:
    with open('todo.txt', 'r') as file:
        tasks = file.read().splitlines()
except FileNotFoundError:
    pass

print(tasks)
tasks_split = []
for task in tasks:
    split_task = task.split('-')
    if len(split_task) != 4:
        continue
    tasks_split.append(split_task)

if args.display:
    for task in tasks_split:
        print(f"ID: {task[0]}"
              f"Description: {task[1]}"
              f"Category: {task[2]}"
              f"Status: {task[3]}")
        
if args.add:
    max_id = 0
    for task in tasks_split:
        if int(task[0]) > int(max_id):
            max_id = int(task[0])
    new_task = [str(max_id + 1), args.add, args.category, "Incomplete"]
    tasks_split.append(new_task)
    with open("todo.txt", "w") as file:
        for task in tasks_split:
            file.write("{task} \n")


