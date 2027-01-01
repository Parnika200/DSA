s="12345092"
c=-1
for i in range(len(s)):
    if int(s[i])%2!=0:
        c=i

if c==-1:
    print("")
else:
    print(int(s[:c+1]))