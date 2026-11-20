n = 5

for i in range(1,n):
    print("  " * (n-i), end="")

    for j in range(i):
        print("*", end=" ")

    print()


n=6
for i in range(n):
    print(" "*(n-i-1),end="")
    for j in range(i+1):
        print("*",end=" ")
    
    print()