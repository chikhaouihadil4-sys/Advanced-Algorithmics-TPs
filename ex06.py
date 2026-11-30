

x = int(input("Enter x: "))

if x % 2 != 0:
    print(x)
else:
    S = 0

    for i in range(1, x + 1):
        S = S + i

    print(S)
