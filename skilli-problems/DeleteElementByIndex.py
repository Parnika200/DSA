a=[1,2,3,5,6,7]
p=2
for i in range(p,len(a)-1):
    a[i]=a[i+1]
a[-1]=0
print(a)