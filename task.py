def task():
    while True:
        task = []
        taskedit = input("type in your task for the day: ")
        choice = input("do you wanna add time? (Y/N): ")
        if choice in "Yy":
            time = input("enter the time you wanna assign this task to: ")
            print("your todays task is:\n", taskedit,"-", time)
        else:
            print("your todays task is:", taskedit)
        task.append(taskedit)    
        choicefinal = input("do you want to add another task? (Y/N): ")
        if choicefinal in "Nn":
            break
        print("Your tasks for the day are:")
        for t in task:
            print("-", t)
task() 