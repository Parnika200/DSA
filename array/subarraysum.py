nums=[1,2,3]
k=3
c=0
for i in range(len(nums)):
    s=0
    for j in range(i,len(nums)):
        s+=nums[j]

        if s==k:
            c+=1

print(c)