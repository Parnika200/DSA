a=[1,2,3,4,5]
c=[]

for i in range(len(a)):
    c.append(a[i])
    c.append(0)

print(c[:len(a)])