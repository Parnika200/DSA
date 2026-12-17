arr = [5,10,15,20,25,30]

for i in range(3, len(arr)-1):
    arr[i] = arr[i+1]

arr[len(arr)-1] = 0

print(arr)