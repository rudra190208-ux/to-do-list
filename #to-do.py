#to-do
def todo():
    while True:
        task = input("Enter a task or type'exit to quit':")
        if task.lower()=="exit":
            break
        else:
            with open("todo.txt", "a") as file:
                file.write(task + "\n")
                print("Task added to the to-do list.")
                write = input("Do you want to view your to-do list? (Y/N): ")
                if write in "Yy":
                    with open ("todo.txt",'r') as file:
                        print("your task of the day are:")
                        for line in file:
                            print ("-", line.strip())
todo()

