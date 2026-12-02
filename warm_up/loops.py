def searchElement(arr, target):
    for i in range (len(arr)):
        if arr[i] == target:
            return i
    return -1
arr = [4,2,0,10,5,6, -1, -2, -10, 11, -8, 11]

def countNegatives(arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] < 0:
            count+=1
    return count

def findMax(arr):
    # max = minimum number possible in python
    max = float('-inf')
    for i in range(len(arr)):
        if arr[i] > max:
            max = arr[i]
    return max

def secondLargest(arr):
    if len(arr) < 2:
        return None
    largest = float('-inf')
    secondLargest = float('inf')
    for i in range(len(arr)):
        if arr[i] > largest:
            secondLargest = largest
            largest = arr[i]
        elif (arr[i] > secondLargest and arr[i] != largest):
            secondLargest = arr[i]
    return (largest, secondLargest)

print(searchElement(arr, 10))
print(countNegatives(arr))
print(findMax(arr))
print(secondLargest(arr))