s="abcdabc"

max=0
se=set()
for i in range(len(s)):
    
    if s[i] in se:
        break
    se.add(s[i])
    if len(se)>max:
        max=len(se)

print(max)