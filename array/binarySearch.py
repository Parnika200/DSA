nums=[1,2,3,4,5,6]
l=0
r=len(nums)-1
target=3

while l<=r:
    mid=(l+r)//2
    if mid==target:
        print("found")
        break
    elif mid<target:
        l=mid+1
    elif mid>target:
        r=mid-1
else:
    print("not found")