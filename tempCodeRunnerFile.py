l = []
def add_begin(data):
    global l
    if len(l) == 0:
        head = data
        tail = data
        l.append(data)
    
    elif len(l) > 0:

        head = data
        l = [data] + l
        tail = l[-1]

def add_last(data):
    global l
    if len(l) == 0:
        head = data
        tail = data
        l.append(data)
    
    elif len(l) > 0:
        tail = data
        l.append(data)
        head = l[0]

def add_any_location(data, position):
    global l
    if position < 0 or position > len(l):
        print("Invalid position")
        return
    l.insert(position, data)

print("Menu \n1. Add at the beginning \n2. Add at the end \n3. Add at any location \n4. Exit")
choice = int(input("Enter your choice: "))
while True:
    match choice:
        case 1:
            data = int(input("Enter a value to add at the beginning: "))
            add_begin(data)
            print("Updated list:", l)
            break
        case 2:
            data = int(input("Enter a value to add at the end: "))
            add_last(data)
            print("Updated list:", l)
            break
        case 3:
            data = int(input("Enter a value to add: "))
            position = int(input("Enter the position: "))
            add_any_location(data, position)
            print("Updated list:", l)
            break
        case 4:
            exit()
            break