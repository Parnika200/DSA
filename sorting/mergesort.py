"""
merge sort divides array into half until there is one element
in each arrat.
then it merges those elements in sorted order.

uses divide and conquer

used for large arrays

best,worst case - o(n log n)
"""
def merge(a):
    if len(a)<=1:
        return a

    mid=len(a)//2
    left=merge(a[:mid])
    right=merge(a[mid:])
    i=0
    j=0
    res=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            res.append(left[i])
            i+=1
        else:
            res.append(right[j])
            j+=1

    res.extend(left[i:])
    res.extend(right[j:])
    return res

print(merge([2,3,1,4,5]))