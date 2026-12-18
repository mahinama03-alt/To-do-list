
tasks=[]

while True:
    print("----------TO DO LIST-----------")
    print("1. add new task")
    print("2. delete task")
    print("3. mark task as completed")
    print("4. view all tasks")
    print("5. exit")

    c=int(input("enter your choice:"))

#add task
    if c==1:
        t=input("enter the task:")
        l=tasks.append(t)
        print("task added!!")

#delete task
    elif c==2:
        if len(tasks)==0:
            print("no task available to delete")
        else:
            for i in range(len(tasks)):
                [print(i+1, '.', tasks[i])]
            n=int(input("enter the task number to delete:"))

        if n>=1 and n<=len(tasks):
             d=tasks.pop(n-1)
             print("task deleted")
        else:
            print("invalid task number")

#view tasks
    elif c==4:
        if len(tasks)>0:
            for i in range(len(tasks)):
                print(i+1, tasks[i])
        else:
            print("the task list is empty!!")
#exit
    elif c==5:
        print("thankyou!!")
        break

#mark as complete
    elif c==3:
        if len(tasks)==0:
            print("no task available")
        else:
            for i in range(len(tasks)):
                print(i+1,'.',tasks[i])
            x=int(input("enter the task you want to mark complete:"))
        if x>=1 and x<=len(tasks):
            print("task completed:",tasks[x-1])
            tasks[x-1]=tasks[x-1]+'(completed)'
        else:
            print("invalid task number")

    else:
        print("invalid choice")

