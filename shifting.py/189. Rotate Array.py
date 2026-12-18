"""
rotate array by k value
"""

nums=[1,2,3,4,5,6,7,8,9]
k=5
nums.reverse()
nums[:k]=reversed(nums[:k])
nums[k:]=reversed(nums[k:])
print(nums)