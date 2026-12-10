# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

# Exercise 1
LinkedList = []
for x in range(6):
    if x < 5:
        LinkedList.append([-1, x + 1])
    else:
        LinkedList.append([-1, -1])
FirstNode = -1
FirstEmpty = 0

def IsEmpty():
    return FirstNode == -1


def IsFull():
    return FirstEmpty == -1


# Exercise 2
def Traverse():
    global LinkedList, FirstNode
    Result = []
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        Result.append(LinkedList[CurrentPointer][0])
        CurrentPointer = LinkedList[CurrentPointer][1]
    return Result



# Exercise 3
def Search(Data):
    global LinkedList, FirstNode
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        if LinkedList[CurrentPointer][0] == Data:
            return CurrentPointer
        CurrentPointer = LinkedList[CurrentPointer][1]
    return -1


def CountNodes():
    global LinkedList, FirstNode
    Count = 0
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        Count = Count + 1
        CurrentPointer = LinkedList[CurrentPointer][1]
    return Count


# Exercise 4
def InsertFront(Data):
    global LinkedList, FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = FirstNode
    FirstNode = NewNode
    return True


# Exercise 5
def InsertEnd(Data):
    global LinkedList, FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = -1
    if FirstNode == -1:
        FirstNode = NewNode
    else:
        CurrentPointer = FirstNode
        while LinkedList[CurrentPointer][1] != -1:
            CurrentPointer = LinkedList[CurrentPointer][1]
        LinkedList[CurrentPointer][1] = NewNode
    return True

