a = []
nums=[1,2,3,4]
for i in range(len(nums)):
        m = 1

        for j in range(len(nums)):
            if j == i:
                 continue

            m = m * nums[j]

        a.append(m)

print(a)