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

a=[1,0,3,4,9,2]
print(merge(a))
