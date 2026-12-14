arr = [1,2,3,4,5,6,7]
l = 0
r = len(arr) - 1
target = 101
while(l<r):
    if(arr[l]+arr[r] == target):
        print("Pair Found")
        print(arr[l])
        print(arr[r])
        break
    elif(arr[l]+arr[r] < target):
        l = l + 1
    elif(arr[l]+arr[r] > target):
        r = r - 1
else:
        print("pair not found")
print("completed")