arr = [1,2,3,4,5,6,7]
l = 0
r = len(arr) - 1
target = 11
while(l<r):
    if(l+r == target):
        print("Pair Found")
        print(l)
        print(r)
        break
    elif(l+r < target):
        l = l + 1
    elif(l+r > target):
        r = r - 1
    else:
        print("pair not found")
print("completed")