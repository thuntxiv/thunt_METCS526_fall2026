# METCS 526 Fall 2026 - FINAL EXAM
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys
from binaryHeap import BinaryMaxHeap # Borrowed from my Homework 6 implementation

FLOOD_THRESHOLD = -1
DRAIN_RATE = -1
#------------------------------PROBLEM 2: FLOODING VILLAGE----------------------------

def simulate_flood(cracks:list):
    '''
    Simulates a flood given a list of cracks that appear at certain times with initial
    size values, then prints a message indicating if a flood can be prevented with the
    set parameters by the input file.

    PARAMETERS
        cracks:LIST<(INT,INT)>
            A list of tuples giving (time appeared, initial size) values for each individual crack
    RETURN
        None
    '''
    
    max_flooding = 0
    flood_level = 0

    # Use a binary max heap to store the active cracks, since we only need to
    # fix/access the biggest crack at any given time
    active_cracks = BinaryMaxHeap()

    # Maintain a running total size of all active cracks to efficiently update flood levels
    total_crack_size = 0 
    crack_index = 0
    t = 0    
    
    # Loop until all cracks have appeared and been fixed
    while crack_index < len(cracks) or not active_cracks.is_empty():

        # There are still cracks to appear, but none are active right now.
        # Skip ahead to the next time unit that a crack appears, and drain
        # the water over that time skip all at once
        if active_cracks.is_empty():
            dt = cracks[crack_index][0] - t
            flood_level = max(0, flood_level - dt*DRAIN_RATE)
            t = cracks[crack_index][0]

        # All cracks at time 't' appear. Insert into the max heap
        while crack_index < len(cracks) and cracks[crack_index][0] == t:
            # For later calculations, the max heap stores the crack's initial
            # size subtracted by the time it appears at.
            active_cracks.insert(cracks[crack_index][1] - cracks[crack_index][0])
            
            # Update the running total crack size with the crack's initial size
            total_crack_size += cracks[crack_index][1]
            crack_index += 1

        # Fix the biggest crack right away, if one is present
        if len(active_cracks) > 0:
            # Update the running total crack size by subtracting the crack's
            # CURRENT size.
            #   - Since the heap stores initial size - time at which it appeared,
            #     subtract the heap value plus the total time elapsed since the
            #     simulation began
            total_crack_size -= (active_cracks.extract_max() + t)

        # Update the flood level by adding the current total crack size after
        # adding the cracks at 't' and fixing the biggest crack, then drain the water
        flood_level += total_crack_size
        flood_level = max(flood_level - DRAIN_RATE, 0)

        # Check if the floodwaters have exceeded the allowed amount. End simulation if so
        if flood_level >= FLOOD_THRESHOLD:
            print("FLOOD")
            print(t)
            print(flood_level)
            return

        max_flooding = max(flood_level, max_flooding)
        # To increase the size of every crack by 1, just add the number of active cracks to the running total
        total_crack_size += len(active_cracks)
        t += 1

    print("SAFE")
    print(max_flooding)

def read_input():
    '''
    n (number of cracks)
    Flooding threshold
    Drain rate
    n cracks (Format: '(time) (initial size)')
    '''
    n = int(input()) # Read the number of cracks
    
    # Update global variables for the allowed floodwater amount and the ground drain rate
    global FLOOD_THRESHOLD, DRAIN_RATE
    FLOOD_THRESHOLD = int(input())
    DRAIN_RATE = int(input())
    cracks = []
    # Read time, size values on each following line for each crack
    for line in sys.stdin:
        line = line.strip().split(" ")
        cracks.append((int(line[0]), int(line[1])))
    return cracks

def main():
    cracks = read_input()
    simulate_flood(cracks)

if __name__ == "__main__":
    main()