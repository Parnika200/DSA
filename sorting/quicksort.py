"""
take one pivot element in array, put all smaller elements than pivot at
left and larger at right.

best o(n log n) n means number of inputs and log n means number of times it can be divided by 2 till it reaches 1 (for 8 =24)
worst o(n^2)
"""
def quick(a):
    if len(a)<=1:
        return a

    left=[]
    right=[]
    pivot=a[0]
    for i in range(1,len(a)):
        if a[i]<pivot:
            left.append(a[i])
        else:
            right.append(a[i])

    return quick(left)+[pivot]+quick(right)

print(quick([1,0,3,4,2]))