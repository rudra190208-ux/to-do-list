def todo():
    while True:
        task = input("Enter a task or type 'exit' to quit: ")

        if task.lower() == "exit":
            break

        with open("todo.txt", "a") as file:
            file.write(task + "\n")

        print("Task added to the to-do list.")

    choice = input("Do you want to view your to-do list? (Y/N): ")

    if choice.lower() == "y":
        with open("todo.txt", "r") as file:
            print("\nYour tasks are:")
            for line in file:
                print("-", line.strip())

todo()

