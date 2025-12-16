import argparse


parser = argparse.ArgumentParser(description="A simple todo list")

# Add arguments
parser.add_argument("-d", "--display", help="Display todos/tasks in a todo list", action='store_true')
parser.add_argument("-u", "--update", help="Updates tasks in a todo list")
parser.add_argument("-a", "--add", help="Adds a new task to a todo list")

args = parser.parse_args()



tasks = []
with open('todo.txt', 'r') as file:
    tasks = file.read().splitlines()

print(tasks)
tasks_split = []
for task in tasks:
    print(task)
    print(task.split('-'))
    split_task = task.split('-')
    tasks_split.append(split_task)
    print("id:", split_task[0])
    print("description:", split_task[1])
    print("status:", split_task[3])
    print("category", split_task[2])

# add new task
# what's a new ID value I want to add?
max_id = 0
for task in tasks_split:
    if int(task[0]) > int(max_id):
        max_id = int(task[0])

print(f"{max_id=}")

new_todo = [max_id+1, task_desc, category, status]
tasks_split.append(new_todo)
print(tasks_split)


print(args.display)
print(args.update)

if args.display == True:
    for task in tasks:
        print(task)

if args.add:
    with open('todo_final.txt', 'w') as file:
        task_desc = "figure out final project"
        category = "school work"
        status = "incomplete"
        for task in tasks_split:
            print(task)
            file.write(f"{task[0]} - {task[1]} - {task[2]} - {task[3]}\n")