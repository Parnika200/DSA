"""
In this sorting we make two parts one one array, sorted-unsorted.
find min element and place it at the start.

best and worst case - o(n^2)

bubble sort- large element moves at last
selection sort - min element moves to front
"""

a=[9,2,1,3,5,6]

for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[j]<a[i]:
            a[j],a[i]=a[i],a[j]

print(a)