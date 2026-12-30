a=[1,0,2,0,3,0,5]
c=[]

for i in range(len(a)):
    if a[i]==0:
        c.append(0)
        c.append(0)
    else:
        c.append(a[i])

print(c[:len(a)])