tasks=[]
def add_task():
     task=input("enter task:")
     tasks.append(task)
     print("tasks added succesfully")
def display_task():
    if not tasks:
        print("X task does not found")
    else:
        print("task list")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t}")
def Mark_a_task_as_done():
    choice=int(input("enter the task number wich you want to mask task as done:  "))
    if 1<=choice<=len(tasks):
       tasks[choice-1]+=" ✅" 
       print("mark as done!")
def delete_task():
    choice=int(input("enter the task title number to delete:  "))
    if 1<=choice<=len(tasks):
        removed=tasks.pop(choice-1)
        print("Removied Task succesfully deleted")
    else:
        print("invalid task number")

while True:
    print("1. add_task")
    print("2. display_task")
    print("3 Mark_a_task_as_done")
    print("4 delete_task")
    print("5. exit")
    choice= int(input("choose one option: "))
    if choice==1:
        add_task()
    elif choice==2:
        display_task()
    elif choice==3:
        Mark_a_task_as_done()
    elif choice==4:
        delete_task()
    elif choice==5:
        print("exiting form program")
        break
    else:
        print("you have choosen invali choice")
     