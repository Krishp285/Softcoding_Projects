l = []
head = None
tail = None
def add_begin(data):
    global l, head, tail
    if len(l) == 0:
        head = data
        tail = data
        l.append(data)
    
    elif len(l) > 0:

        head = data
        l = [data] + l
        tail = l[-1]

def add_last(data):
    global l, head, tail
    if len(l) == 0:
        head = data
        tail = data
        l.append(data)
    
    elif len(l) > 0:
        tail = data
        l.append(data)
        head = l[0]

def add_any_location(data, position):
    global l , head, tail
    if position < 0 or position > len(l):
        print("Invalid position")
        return
    elif position == 0:
        add_begin(data)
        head = l[0]
        tail = l[-1]
    elif position == len(l):
        add_last(data)
        head = l[0]
        tail = l[-1]
    else:
        l.insert(position, data)
        head = l[0]
        tail = l[-1]


def delete_begin():
    global l, head, tail
    if len(l) == 0:
        print("List is empty")
        return
    else:
        del l[0] 
        if len(l) == 0:
            head = None
            tail = None
        else:
            head = l[0]
            tail = l[-1]

def delete_last():
    global l, head, tail
    if len(l) == 0:
        print("List is empty")
        return
    else:
        del l[-1]
        if len(l) == 0:
            head = None
            tail = None
        else:
            head = l[0]
            tail = l[-1]

def delete_any_location(index):
    global l, head, tail
    if len(l) == 0:
        print("List is empty")
        return
    elif index < 0 or index >= len(l):
        print("Invalid index")
        return
    else:
        del l[index]
        if len(l) == 0:
            head = None
            tail = None
        else:
            head = l[0]
            tail = l[-1]
def delete_any_location(index):
    global l, head, tail
    if len(l) == 0:
        print("List is empty")
        return
    elif index < 0 or index >= len(l):
        print("Invalid index")
        return
    else:
        del l[index]
        if len(l) == 0:
            head = None
            tail = None
        else:
            head = l[0]
            tail = l[-1]

while True:
    print("Menu \n1. Add at the beginning \n2. Add at the end \n3. Add at any location \n4. delete at the beginning \n5. Delete at the end \n6. Delete at any location \n7. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            data = int(input("Enter a value to add at the beginning: "))
            add_begin(data)
            print("Updated list:", l)
            
        case 2:
            data = int(input("Enter a value to add at the end: "))
            add_last(data)
            print("Updated list:", l)

        case 3:
            data = int(input("Enter a value to add: "))
            position = int(input("Enter the position: "))
            add_any_location(data, position)
            print("Updated list:", l)
          
        case 4:
            delete_begin()
            print("Updated list:", l)
        case 5:
            delete_last()
            print("Updated list:", l)
        case 6:
            index = int(input("Enter the index to delete: "))
            delete_any_location(index)
            print("Updated list:", l)
        case 7:
            exit()
         