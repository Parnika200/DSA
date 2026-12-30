r=3
a=[1,3,4,5,6,7,8]
c=1

while c<=r:
    first=a[0]
    for i in range(len(a)-1):
        a[i]=a[i+1]
    a[-1]=first
    c+=1

print(a)