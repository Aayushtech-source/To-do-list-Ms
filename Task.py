 #To-Do List Manager with File Storage

def  task():
    tasks = [] #empty list
    print("-----WELCOME TO THE TASK  MANAGEMENT APP-----")

    total_task = int(input("Enter how many task you want to add = "))#5
    for i in range(1,total_task + 1):
           task_name = input(f"Enter task {i} =") #enter task 3 =
           tasks.append(task_name)

    print(f"Today's tasks are\n{tasks}")    

    while True:
        operation = int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/stop/"))
        if operation == 1:
            add = input ("Enter task you want to add =")
            tasks.append(add)
            print(f"Task'{add}'has been successfully added...")

        elif operation == 2:
            update_val = input("Enter the  task name you want to update =")
            if update_val in tasks:
                up = input ("Enter new tasks =")
                ind = tasks.index(update_val) #2
                tasks[ind] = up
                print("Task updated successfully")
            else:
                print("Task not found")

        elif operation == 3:
            delete_val = input("Enter task you want to delete = ")

            if delete_val in tasks:
                tasks.remove(delete_val)
                print("Task deleted successfully")
            else:
                print("Task not found")

        elif operation == 4:
            print("\nYour Tasks:")
            for t in tasks:
                print("-", t)

        elif operation == 5:
            print("Closing the app...")
            break

        else:
            print("Invalid Input")


task()
                
         