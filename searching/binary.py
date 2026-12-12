a=[10,20,30,50,60] # only works on sorted array
t=20

left=0
right=len(a)-1

while left<=right:
    mid=(left+right)//2

    if a[mid]==t:
        print("found")
        break
    if t<a[mid]:
        right=mid-1
    if t>a[mid]:
        left=mid+1
else:
    print("not found")