#26
def remove_duplicates(arr):
    x = 0
    for i in range(len(arr)):
        if arr[i] > arr[x]:
            x += 1
            arr[x] = arr[i]
    print(arr)
    return x+1

#27
def remove_element(arr, val):
    left = 0
    n = len(arr)
    for right in range(n):
        if (arr[right] != val):
            arr[left] = arr[right]
            left += 1
    print(arr)
    return left


# print(remove_duplicates([0,1,1,1,2,2,3,3,4]))
print(remove_element([0,1,2,2,3,0,4,2], 2))