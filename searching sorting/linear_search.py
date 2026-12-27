arr=list(map(int,input("Enter the array elements:").split()))
key=int(input("Enter element to search :"))
for i in range(len(arr)):
    if arr[i]==key:
        print("Key found at index ",i)
        break 
    else:
        print("key not found")
