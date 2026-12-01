# METCS 526 Fall 2026 - HOMEWORK 7
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys
import random
#------------------------------PROBLEM 1: INSERTION SORT----------------------------

def insertion_sort(arr):
    '''
    Sorts the given array in ascending order using Insertion Sort.

    PARAMETERS
        arr:LIST<INT>
            A list of integers to be sorted
    RETURN
        None
    '''
    for i in range(len(arr)):
        key = arr[i] # The first element of the unsorted part of the list
        j = i - 1 # The rightmost element of the sorted portion of the list
        # Shift over the sorted elements until the key's proper sorted spot is found
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

def create_input_file():
    '''
    Creates a text file with an integer on each line, intended for use as inputs for
    all three sorting algorithm programs (insertion, merge, quick)
    '''
    with open(".\\test_files\\sort_large.txt", mode='w') as num_file:
        for i in range(500):
            num_file.write(str(random.randint(-200, 200)))
            num_file.write("\n")

def main():
    '''
    Reads the input file piped into stdin with integers on each line, then sorts them in ascending
    order via insertion sort
    '''
    arr= []
    for line in sys.stdin:
        arr.append(int(line.strip()))
    print(f"Input: {arr}")
    insertion_sort(arr)
    print(f"After sort: {arr}")

if __name__ == "__main__":
    main()
    