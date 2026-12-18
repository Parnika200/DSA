nums=[1,2,3,4,5,6,7,8,9]
k=5
j=0
while j<5:
    l=nums[-1]
    for i in range(len(nums)-1,0,-1):
        nums[i]=nums[i-1]
    nums[0]=l
    j+=1
print(nums)