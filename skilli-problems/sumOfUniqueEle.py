nums=[1,2,3,2,3,7]
sum=0
for i in nums:
    if nums.count(i)==1:
        sum+=i
print(sum)