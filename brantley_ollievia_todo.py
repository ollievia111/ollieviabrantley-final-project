import argparse


parser = argparse.ArgumentParser(description="A simple todo list")


parser.add_argument("-d", "--display", help="Display todos/tasks in a todo list", action='store_true')
parser.add_argument("-c", "--category", help="Category for the new task", default="None")
parser.add_argument("-a", "--add", help="Adds a new task to a todo list")
parser.add_argument("-s", "--status", help="Gives a status to your task", default="Incomplete")
parser.add_argument("-f", "--file", help="Select a file for your list to go to", default="todolist.txt")
parser.add_argument("-u", "--update", help="Update a task in a list", action="store_true")
parser.add_argument("-i", "--id", help="Pick the ID of the task you want to update")
parser.add_argument("-p", "--pick", help="Choose which part of a task you're going to update")
parser.add_argument("-t", "--text", help="The updated text for selected value in a list")

args = parser.parse_args()

tasks = []
try:
    with open(args.file, 'r') as file:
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

task_values = {"description": 1, "category": 2, "status": 3}
#allows for each part of a task to be accessed in order for --update to work

if args.display:
    for task in tasks_split:
        print(f"ID: {task[0]}"
              f"Description: {task[1]}"
              f"Category: {task[2]}"
              f"Status: {task[3]}")
#how to display the task
        
if args.add:
    max_id = 0
    for task in tasks_split:
        if int(task[0]) > int(max_id):
            max_id = int(task[0])
    new_task = [str(max_id + 1), args.add, args.category, "Incomplete"]
    tasks_split.append(new_task)
    print(tasks_split)
    with open(args.file, "w") as file:
        for task in tasks_split:
            file.write(f"{task[0]} - {task[1]} - {task[2]} - {task[3]}\n")
    print("New task has been created")
#creates a new task using --add

if args.update:
        if int(task[0]) == args.id:
            index = task_values[args.pick]
            task[index] = args.text
            with open(args.file, "w") as file:
                for task in tasks_split:
                    file.write(f"{task[0]} - {task[1]} - {task[2]} - {task[3]}\n")
            print("Task updated")
#updates previous parts of a task like status or description
