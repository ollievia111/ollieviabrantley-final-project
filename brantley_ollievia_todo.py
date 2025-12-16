import argparse


parser = argparse.ArgumentParser(description="A simple todo list")


parser.add_argument("-d", "--display", help="Display todos/tasks in a todo list", action='store_true')
parser.add_argument("-c", "--category", help="Category for the new task", default="None")
parser.add_argument("-a", "--add", help="Adds a new task to a todo list")
parser.add_argument("-u", "--update", help="Update part of a todo list", action="store_true")

args = parser.parse_args()



tasks = []
try:
    with open('todo.txt', 'r') as file:
        tasks = file.read().splitlines()
except:
    pass

print(tasks)
tasks_split = []
for task in tasks:
    print(task)
    print(task.split('-'))
    split_task = task.split('-')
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
            file.write(f"{task} \n")

if args.update:
