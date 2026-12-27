a=[90,0,20,1,3]

l=0
r=len(a)-1

while l<=r:
    mid=(l+r)//2
    if a[mid]==20:
        print("found")
        break
    elif a[mid]<20:
        l=mid+1
    else:
        r=mid-1
