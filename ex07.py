

A = list(map(float, input("Enter array elements separated by spaces: ").split()))

n = len(A)
averages = []

for i in range(n):
    S = 0

    for j in range(i + 1):
        S = S + A[j]

    average = S / (i + 1)
    averages.append(average)

print("Prefix averages =", averages)
