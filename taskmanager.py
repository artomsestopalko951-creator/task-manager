import time
listm = []

while True:
    print("1.add task")
    print("2.task list")
    print("3.delete first task")
    print("4.close")


    choise = input("choise number: ")
    if choise == "1":
        listm.append(input("add task: "))

    elif choise == "2":
        print(listm)
        time.sleep(2)

    elif choise == "3":
        listm.remove(listm[0])
        time.sleep(1)

    elif choise == "4":
        break




