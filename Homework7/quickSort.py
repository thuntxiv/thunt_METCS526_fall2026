# METCS 526 Fall 2026 - HOMEWORK 7
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys

#------------------------------PROBLEM 1: QUICKSORT----------------------------
def quick_sort(arr:list, low:int, high:int):
    '''
    Sorts the given list in ascending order via the quick sort method.

    PARAMETERS
        arr:LIST<INT>
            The list of integers to be sorted
        low:INT
            The bottom index of the current portion of the list to sort
        high:INT
            The top index of the current portion of the list to sort
    RETURN
        None
    '''
    # If low = high, the list is 1 element and is already sorted by definition
    if low < high:
        # Partition the list
        p = partition(arr, low, high)
        # Call quick sort recursively on the partitioned halves of the list
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p+1, high)

def partition(arr:list, low:int, high:int):
    '''
    Helper function for quick sort that rearranges the elements of the list based around
    a pivot, which is chosen from the element at the last index in the list

    PARAMETERS
        arr:LIST<INT>
            The list of integers to partition
        low:INT
            The bottom index of the current portion of the list to partition
        high:INT
            The top index of the current portion of the list to partition
    RETURN
        INT
            The index of the pivot value after the partition
    '''
    pivot = arr[high] # Use the value at the highest index as the pivot
    i = low - 1
    # Iterate through the current list portion and rearrange elements so that
    # all ints <= pivot are grouped to the left, and all ints > pivot are
    # grouped to the right
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    # Place the pivot right after the <= portion of the list
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

def main():
    '''
    Reads the stdin input file for integers on each line, then sorts and prints them in ascending order.
    '''
    arr= []
    for line in sys.stdin:
        arr.append(int(line.strip()))
    print(f"Input: {arr}")
    quick_sort(arr, 0, len(arr) - 1)
    print(f"After sort: {arr}")

if __name__ == "__main__":
    main()
    