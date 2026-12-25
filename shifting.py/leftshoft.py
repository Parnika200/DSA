a= [1,2,3,4,5,6,7]
k = 3

for i in range(k):
    f=a[0]
    for j in range(len(a)-1):
        a[j]=a[j+1]
    a[-1]=f

print(a)
