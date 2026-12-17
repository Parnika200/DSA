a = [5, 10, 15, 20, 25]

for i in range(len(a)-1, 2, -1):
    a[i] = a[i-1]

a[2] = 0

print(a)