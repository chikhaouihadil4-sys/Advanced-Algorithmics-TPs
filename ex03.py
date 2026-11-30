

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


def search_bst(root, X):
    P = root

    while P is not None and P.data != X:
        if X < P.data:
            P = P.left
        else:
            P = P.right

    if P is None:
        print("Value not found")
    else:
        print("Value found")


root = None
N = int(input("How many values in the tree? "))

for i in range(N):
    value = int(input("Enter a value: "))
    root = insert(root, value)

X = int(input("Enter the value to search for: "))
search_bst(root, X)
