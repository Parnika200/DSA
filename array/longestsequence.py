nums=[1,2,4,100,300,8,0]

a=sorted(set(nums))
c=1
m=1
for i in range(len(a)-1):
    if a[i]+1==a[i+1]:
        c+=1
    else:
        c=1

    if c>m:
        m=c

print(m)