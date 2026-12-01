# METCS 526 Fall 2026 - HOMEWORK 7
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys
import random

#------------------------------PROBLEM 2: RADIX SORT----------------------------
def radix_sort(arr:list, numdigits):
    '''
    Returns an array containing the elements or arr sorted in ascending order via radix sort with a radix of 10.

    PARAMETERS
        arr:LIST<INT>
            A list of positive integers
        numdigits
            The maximum number of digits that an element in arr has
    RETURN
        LIST<INT>
            A list with the elements in arr sorted in ascending order
    '''
    nums = arr.copy()

    # Normalize number of visible digits across all elements with 10^d (d = numdigits)
    normalization = 10**numdigits
    for i in range(len(nums)):
        nums[i] += normalization

    # Loop for each digit that the numbers in arr can have
    for k in range(0, numdigits):
        buckets = [[] for _ in range(10)] # Radix of 10: Buckets for digits 0-9
        # Distribute elements into buckets based on the current digit's value for each integer
        for num in nums:
            digit = num // 10**k % 10
            buckets[digit].append(num)
        # Collect the numbers from the buckets, preserving the order they were added within each bucket (stable)
        nums = buckets[0] + buckets[1] + buckets[2] + buckets[3] + buckets[4] + buckets[5] + buckets[6] + buckets[7] + buckets[8] + buckets[9]
    # Undo the normalization
    for i in range(len(nums)):
        nums[i] -= normalization
    return nums

def create_input_file():
    '''
    Creates a file with positive integers on separate lines, intended to be used as input
    for the radix sort
    '''
    with open(".\\test_files\\radix_medium.txt", mode='w') as num_file:
        for i in range(50):
            num_file.write(str(random.randint(0, 200)))
            num_file.write("\n")

def main():
    '''
    Reads the stdin file for positive integers on separate lines, then sorts and prints those integers
    in ascending order via radix sort.
    '''
    arr= []
    max_digits = 0
    for line in sys.stdin:
        line = line.strip()
        if len(line) > max_digits:
            max_digits = len(line)
        arr.append(int(line.strip()))
    print(f"Input: {arr}")
    arr = radix_sort(arr, max_digits)
    print(f"After sort: {arr}")

if __name__ == "__main__":
    main()
    