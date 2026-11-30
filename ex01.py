
def max(A):
    Max = A[0]

    for i in range(1, len(A)):
        if A[i] > Max:
            Max = A[i]

    return Max


N = int(input("Enter the num of elements: "))
A = []

for i in range(N):
    value = int(input("Enter an integer: "))
    A.append(value)

print("Max =", max(A))
