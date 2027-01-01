a=[1,2,3,4,5,6]
r=3

for i in range(r):
    l=a[-1]
    for j in range(len(a)-1,0,-1):
        a[j]=a[j-1]
    a[0]=l
print(a)