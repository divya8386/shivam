def hashing(key, size):
    return (key % size)

def insert(table, size):
    key = int(input("Enter the key: "))
    ind = hashing(key, size)
    init = ind
    if table[ind] != None:
        while table[init] != None:
            init = (init + 1) % size
            if init == ind:
                print("No space to insert.")
                return
    table[init] = key
    print(f"{key} was successfully inserted.")
   
def display(table):
    for i in table:
        print(f"[{i}]")
       
def search(table, size):
    x = int(input("Enter the target value to search: "))
    ind = hashing(x, size)
    init = ind
    while(table[init] != None):
        if (table[init] == x):
            print(f"The target value is in cell number - {init+1}.")
            return
        else:
            init = (init + 1)%size
            if (init == ind):
                break
    print("The target value is not in the table.")

def delete(table, size):
    x = int(input("Enter the target value to delete: "))
    ind = hashing(x, size)
    init = ind
    while(table[init] != None):
        if (table[init] == x):
            print(f"The target value was deleted.")
            table[init] = None
            return
        else:
            init = (init + 1)%size
            if (init == ind):
                break
    print("The target value is not in the table.")
   
           
   
def menu():
    size = int(input("Enter the size for the hash table: "))
    table = [None] * size
   
    while(True):
        print("""\nEnter the number corresponding to a function to execute it:
                Exit - 0
                Insert data - 1
                Display - 2
                Search - 3
                Delete - 4
             """)
        choice = int(input(">> "))
       
        if choice == 0:
            return
        elif choice == 1:
            insert(table, size)
        elif choice == 2:
            display(table)
        elif choice == 3:
            search(table, size)
        elif choice == 4:
            delete(table, size)
        else:
            print("Invalid choice, choose again...")
           
menu()
