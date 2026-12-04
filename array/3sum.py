nums = [-1,0,1,2,-1,-4]

a=[]
for i in range(len(nums)-1):
    for j in range(i+1,len(nums)):
        for c in range(j+1,len(nums)):
            if nums[i]+nums[j]+nums[c]==0:
                t=sorted([nums[i],nums[j],nums[c]])
                if t not in a:
                    a.append(t)

print(a)