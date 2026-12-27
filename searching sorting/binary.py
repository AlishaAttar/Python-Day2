arr=list(map(int,input("Enter the arr ele in sorted order:").split()))
key=int(input("Enter the ele to be searched :"))
low=0
high=len(arr)-1
while low<=high:
    mid=low+high//2
    if arr[mid]==key:
        print("key found in the array at index",mid)
        break
    elif arr[mid]<key:
        low=mid+1
    else :
        high=mid+1        
          