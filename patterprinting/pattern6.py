n = 5

for i in range(1,n):
    print("  " * (n-i), end="")

    for j in range(i):
        print("*", end=" ")

    print()


