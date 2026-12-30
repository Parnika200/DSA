a=[10,20,30,40,50,60]
t=2

l=0
r=len(a)
while l<=r:
    mid=(l+r)//2
    if a[mid]==t:
        print("found")
        break
    if a[mid]<t:
        l=mid+1
    else:
        r=mid-1
else:
    print("not found")
    