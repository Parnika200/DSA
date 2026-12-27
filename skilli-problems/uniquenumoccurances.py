nums=[1,2,2,3,3,3]

d={}
for i in nums:
    d[i]=d.get(i,0)+1

s=set(d.values())
if len(s)==len(d.values()):
    print("true")
else:
    print("false")