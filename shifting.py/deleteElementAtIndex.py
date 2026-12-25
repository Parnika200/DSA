a=[10,20,30,40,50]
p=1
for i in range(p,len(a)-1):
    a[i]=a[i+1]
a[-1]=0
print(a)