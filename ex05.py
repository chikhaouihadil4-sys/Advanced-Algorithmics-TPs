
def tab_max(A):
    currentMax = A[0]
    assignments = 1
    comparisons = 0

    for i in range(1, len(A)):
        comparisons += 1

        if currentMax < A[i]:
            currentMax = A[i]
            assignments += 1

    print("Maximum =", currentMax)
    print("Assignments =", assignments)
    print("Comparisons =", comparisons)


A = list(map(int, input("Enter array elements: ").split()))
tab_max(A)
