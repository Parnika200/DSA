n=[1,2,3,4,5,6]

m=len(n)
for i in range(len(n)-1,-1,-1):
    n.insert(i+1,0)

print(n[:m])