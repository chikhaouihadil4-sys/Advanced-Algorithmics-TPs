
A = list(map(int, input("Enter array elements separated by spaces: ").split()))
element = int(input("Enter the element to search for: "))

i = 0

while i < len(A) and A[i] != element:
    i = i + 1

if i < len(A):
    print("Index =", i)
else:
    print("Value not found")
