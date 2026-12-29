def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    while True:
        while i<=high and arr[i]<=pivot:
            i+=1
        while arr[j]>pivot:
            j-=1
        if i>=j:
            break
        arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]    
    return j
def quick_sort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)
        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)
def display(arr):
    print("Sorted arr:",arr)        
arr=(list(map(int,input("Enter :").split()))) 
quick_sort(arr,0,len(arr)-1)
display(arr)       