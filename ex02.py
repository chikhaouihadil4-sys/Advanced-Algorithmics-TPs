
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


Head = None

Value = int(input("Enter the new value: "))

NewNode = Node(Value)
NewNode.next = Head
Head = NewNode

P = Head

while P is not None:
    print(P.data)
    P = P.next
