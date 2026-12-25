n=int(input("write len of array"))
a=[]

for i in range(n):
    num=int(input("enter array element"))
    a.append(num)

t=int(input("enter target"))

def binary(a,t):
    left=0
    right=len(a)-1

    while left<=right:
        mid=(left+right)//2
        if a[mid]==t:
            print("found")
            break
        if a[mid]>t:
            right=mid-1
        if a[mid]<t:
            left=mid+1
    else:
        print("not found")

binary(a,t)
