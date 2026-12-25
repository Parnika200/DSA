n=int(input("write len of array"))
a=[]
for i in range(n):
    num=int(input("enter array element"))
    a.append(num)

def quick(a,low,high):
    if low<high:
        pivote=a[low]
        i=low+1
        j=high

        while i<=j:
            while i<=high and a[i]<=pivote:
                i+=1
            while a[j]>pivote:
                j-=1
            if i<j:
                a[i],a[j]=a[j],a[i]
        a[low],a[j]=a[j],a[low]
        p=j
        quick(a,low,p-1)
        quick(a,p+1,high)

quick(a,0,len(a)-1)
print(a)