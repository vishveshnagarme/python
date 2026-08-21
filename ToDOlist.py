tasks = []

while True:
    action = input("Type 'add', 'show', or 'quit': ").lower()

    if action == "add":
        task = input("Enter your task: ")
        tasks.append(task)
    elif action == "show":
        print("Your tasks:", tasks)
    elif action == "quit":
        break