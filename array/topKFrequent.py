d={}
nums=[1,2,3,1,2,3,1,3,4,3,2,2,1,1]
a=[]
k=2

for i in nums:
    d[i]=d.get(i,0)+1

for i in range(k):
    m=max(d,key=d.get)
    a.append(m)
    del d[m]

print(a)