def quick(arr,low,high):
    if low<high:
        pivote=arr[low]
        i=low+1
        j=high

        while i<=j:
            while i<=high and arr[i]<=pivote:
                i+=1
            while arr[j]>pivote:
                j-=1

            if i<j:
                arr[i],arr[j]=arr[j],arr[i]
        arr[low],arr[j]=arr[j],arr[low]
        p=j

        quick(arr,low,p-1)
        quick(arr,p+1,high)

arr=[3,4,1,0,5,7]
quick(arr,0,len(arr)-1)
print(arr)