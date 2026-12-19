"""
In bubble sort you compare adjacent elements in array and swap them.
in each pass larger number moves to the last.
It is easy when array has less number of elements, should not be used when
array has many elements.

best case - o(n)
worst case - o(n^2)
"""

a=[1,4,8,0,2]

for i in range(len(a)):
    for j in range(len(a)-1-i):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]

print(a)