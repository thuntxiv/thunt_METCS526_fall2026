# METCS 526 Fall 2026 - HOMEWORK 7
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys

#------------------------------PROBLEM 1: MERGE SORT----------------------------

def merge_sort(arr):
    '''
    Returns an list with all elements in arr sorted in ascending order via merge sort.

    PARAMETERS
        arr:LIST<INT>
            A list of integers
    RETURN
        LIST<INT>
            A list with the same elements as arr sorted in ascending order.
    '''
    # Base case: A list of 1 element is sorted
    if len(arr) <= 1:
        return arr
    # Split the list down the middle
    mid = len(arr) // 2

    # Recursively call on each split list
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Use merge() to join the split lists together and sort the elements during each join
    return merge(left, right)

def merge(left:list, right:list):
    '''
    Helper function for merge_sort; Returns left and right joined into a single list,
    sorted in ascending order

    PARAMETERS
        left:LIST<INT>
            The left list to join (already sorted)
        right:LIST<INT>
            The right list to join (already sorted)
    RETURN
        LIST<INT>
            The joined list of left and right with their elements sorted in ascending order
    '''
    result = []
    i = 0
    j = 0

    # Iterate through the lists, and build the resultant list by repeatedly adding the lesser of the
    # two lists' first elements. The lists must be sorted. 
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Append the remaining elements after one of the lists is exhausted
    if i < len(left):
        result += left[i:]
    else:
        result += right[j:]
    return result


def main():
    '''
    Reads the stdin input file for integers on separate lines, then sorts them in ascending
    order via merge sort.
    '''
    arr= []
    for line in sys.stdin:
        arr.append(int(line.strip()))
    print(f"Input: {arr}")
    print(f"After sort: {merge_sort(arr)}")

if __name__ == "__main__":
    main()
    