n=int(input("write len of array"))
a=[]
for i in range(n):
    num=int(input("enter array element"))
    a.append(num)

def bubble(a):
    for i in range(len(a)):
        for j in range(len(a)-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]


bubble(a)
print(a)