# METCS 526 Fall 2026 - FINAL EXAM
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys
from collections import deque
#------------------------------PROBLEM 1: LONGEST SKI RUN----------------------------
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    '''
    A Simple FIFO Queue using a singly-linked list structure
    '''
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, value):
        if self.size == 0:
            self.head = Node(value)
            self.tail = self.head
        else:
            self.tail.next = Node(value)
            self.tail = self.tail.next
        self.size += 1

    def dequeue(self):
        if self.size < 1:
            raise ValueError("Queue is empty")
        val = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return val

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def print_queue(self):
        curr_node = self.head
        while curr_node is not None:
            print(curr_node.value, end=" ")
            curr_node = curr_node.next

def find_longest_downhill(mountain:list, n:int, m:int):
    '''
    Given a matrix representing a mountain's topography and its dimensions, returns
    the longest possible path of strictly decreasing points along the mountain.

    PARAMETERS
        mountain:LIST<LIST<INT>>
            A 2-D matrix representing elevations at different points on the mountain
        n:INT
            The number of columns in the matrix
        m:INT
            The number of rows in the matrix
    RETURN
        INT
            The longest possible path along points of decreasing value down the mountain
    '''
    # DP matrix storing the longest downhill path starting from each cell
    path_lengths = [[0 for _ in range(n)] for _ in range(m)]
    # Matrix storing the number of lower-valued neighbors that need to be processed before the cell
    #   can be enqueued for processing
    unprocessed_neighbors = [[0 for _ in range(n)] for _ in range(m)]
    cell_queue = Queue()

    # Initialization: Check for local minima, set remaining counts, populate the queue
    for row in range(len(mountain)):
        for col in range(len(mountain[0])):
            neighbors = get_valid_neighbors(mountain, row, col)
            for nx, ny in neighbors:
                if mountain[row][col] > mountain[nx][ny]:
                    unprocessed_neighbors[row][col] += 1
            # If no neighbors are strictly smaller, add to queue for processing 
            if unprocessed_neighbors[row][col] == 0:
                cell_queue.enqueue((row, col))

    # Process cells from the queue and add new cells if all lower neighboring cells have been processed
    while not cell_queue.is_empty():
        cell = cell_queue.dequeue()
        neighbors = get_valid_neighbors(mountain, cell[0], cell[1])

        # Check and update neighbors
        for nx, ny in neighbors:
            n_val = mountain[nx][ny]
            if n_val > mountain[cell[0]][cell[1]]:
                # Update DP (longest path downhill) values for neighboring cells if they're larger
                path_lengths[nx][ny] = max(path_lengths[nx][ny], path_lengths[cell[0]][cell[1]] + 1)
                # Update remaining values for neighboring cells
                unprocessed_neighbors[nx][ny] -= 1

                # If no more remaining cells to be processed, enqueue the neighbor
                if unprocessed_neighbors[nx][ny] == 0:
                    cell_queue.enqueue((nx,ny))
    # Return the longest downhill path found
    return max([max(row) for row in path_lengths])

def get_valid_neighbors(mountain, row, col):
    '''
    Given a point's coordinates, returns each valid neighboring cell's
    coordinates
    '''
    valid_neighbors = []

    if row - 1 >= 0:
        # Cell above
        valid_neighbors.append((row - 1, col))
        if col - 1 >= 0:
            # Top left cell
            valid_neighbors.append((row - 1, col - 1))
        if col + 1 < len(mountain[0]):
            # Top right cell
            valid_neighbors.append((row - 1, col + 1))
    if row + 1 < len(mountain):
        # Cell below
        valid_neighbors.append((row + 1, col))
        if col - 1 >= 0:
            # Bottom left cell
            valid_neighbors.append((row + 1, col - 1))
        if col + 1 < len(mountain[0]):
            # Bottom right cell
            valid_neighbors.append((row + 1, col + 1))
    if col - 1 >= 0:
        # Left cell
        valid_neighbors.append((row, col - 1))
    if col + 1 < len(mountain[0]):
        # Right cell
        valid_neighbors.append((row, col + 1))
    return valid_neighbors

def print_matrix(matrix:list):
    '''
    Helper function to print a matrix to stdout with one row per line
    '''
    for row in matrix:
        print(row)

def main():
    m = int(input().strip())
    n = int(input().strip())
    mountain = [[] for _ in range(m)]
    for i in range(m):
        mountain[i] = input().strip().split(" ")
        mountain[i] = [int(x) for x in mountain[i]]

    print(find_longest_downhill(mountain, n, m))

if __name__ == "__main__":
    main()