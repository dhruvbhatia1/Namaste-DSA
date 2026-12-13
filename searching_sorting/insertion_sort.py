def insertion_sort(arr):
    """
    Sorts a list in place using the insertion sort algorithm.

    Parameters:
    arr (list): The list of elements to be sorted.

    Returns:
    list: The sorted list.
    """
    for i in range(1, len(arr)):
        current = arr[i]
        previous_index = i - 1
        while previous_index >= 0 and arr[previous_index] > current:
            arr[previous_index + 1] = arr[previous_index]
            previous_index -= 1
        arr[previous_index + 1] = current
    return arr


arr = [64, 25, 12, 22, 11]
sorted_arr = insertion_sort(arr)
print("Sorted array is:", sorted_arr)